"""Exact development check for B15's FK-incidence posterior bridge.

Fresh rational enumeration, with no imported checker. One connected cubic
plaquette, nonuniform positive source, five BSC overlap copies (one repeated
physical site), and a hard-copy endpoint. This checks actual denominators,
erasure comparison, the FK enhancement identity, and source-cluster bias.
It is not a proof or a critical-lattice simulation.
"""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from pathlib import Path
import json

N = 4
EDGES = [(0, 1), (1, 2), (2, 3), (3, 0)]
TANH_J = [Q(1, 3), Q(1, 2), Q(2, 5), Q(1, 4)]
W = [Q(1), Q(2), Q(3), Q(1, 2)]
COPY_SITES = [0, 1, 2, 3, 0]
BIASES = [Q(1, 2), Q(1, 3), Q(2, 3), Q(1), Q(2, 5)]
REL = [x*x for x in BIASES]
SPINS = list(product((-1, 1), repeat=N))

def prod(xs):
    z = Q(1)
    for x in xs:
        z *= x
    return z

def components(n, links):
    p = list(range(n))
    def root(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x
    for a, b in links:
        a, b = root(a), root(b)
        p[a] = b
    groups = defaultdict(list)
    for x in range(n):
        groups[root(x)].append(x)
    groups = sorted(tuple(x) for x in groups.values())
    labels = [None]*n
    for j, g in enumerate(groups):
        for x in g:
            labels[x] = j
    return groups, labels

weights = {s:prod(1+t*s[a]*s[b] for (a,b),t in zip(EDGES,TANH_J))
           for s in SPINS}
spin_z = sum(weights.values())
sp = {s:p/spin_z for s,p in weights.items()}
field = {s:sum(w*x for w,x in zip(W,s)) for s in SPINS}
C = sum(sp[s]*field[s]**2 for s in SPINS)
F = [sum(sp[s]*field[s]*s[i] for s in SPINS) for i in range(N)]
s_response = [x*x/C for x in F]

qp = defaultdict(Q)
qh = defaultdict(Q)
for sig,tau in product(SPINS,repeat=2):
    q = tuple(x*y for x,y in zip(sig,tau))
    p = sp[sig]*sp[tau]
    qp[q] += p
    qh[q] += p*field[sig]*field[tau]/C
assert sum(qp.values()) == 1 and sum(qh.values()) == 0

def noisy_energy(copy_sites, biases):
    energy = Q(0)
    atoms = 0
    for z in product((-1,1), repeat=len(copy_sites)):
        den = Q(0)
        num = Q(0)
        for q,p in qp.items():
            likelihood = prod((1+b*zj*q[i])/2
                              for i,b,zj in zip(copy_sites,biases,z))
            den += p*likelihood
            num += qh[q]*likelihood
        if den:
            energy += num*num/den
            atoms += 1
        else:
            assert num == 0
    return energy, atoms

masks = []
for flags in product((0,1),repeat=len(COPY_SITES)):
    prob = prod(r if flag else 1-r for r,flag in zip(REL,flags))
    if prob:
        sites = tuple(sorted({i for i,flag in zip(COPY_SITES,flags) if flag}))
        masks.append((flags,sites,prob))
assert sum(p for _,_,p in masks)==1

def hard_energy(sites):
    den, num = defaultdict(Q), defaultdict(Q)
    for q,p in qp.items():
        answer = tuple(q[i] for i in sites)
        den[answer] += p
        num[answer] += qh[q]
    return sum(num[a]**2/p for a,p in den.items() if p)

J_noisy, noisy_atoms = noisy_energy(COPY_SITES,BIASES)
J_erase = sum(p*hard_energy(sites) for _,sites,p in masks)
assert J_noisy <= J_erase

# Physical FK law: p_e=2*tanh(J_e)/(1+tanh(J_e)).
p_edge = [2*t/(1+t) for t in TANH_J]
fk = []
for flags in product((0,1),repeat=len(EDGES)):
    groups,labels = components(N,[e for e,f in zip(EDGES,flags) if f])
    weight = Q(2)**len(groups)*prod(p if f else 1-p
                                   for p,f in zip(p_edge,flags))
    masses = tuple(sum(W[i] for i in g) for g in groups)
    fk.append([flags,groups,labels,masses,weight])
fk_z = sum(z[-1] for z in fk)
for z in fk:
    z[-1] /= fk_z
assert sum(z[-1] for z in fk)==1
assert sum(p*sum(a*a for a in masses) for _,_,_,masses,p in fk)==C

zeta = [sum(p*masses[labels[i]]**2/C
            for _,_,labels,masses,p in fk) for i in range(N)]
for i in range(N):
    assert zeta[i]>=s_response[i]
    assert zeta[i]**2 <= 3*s_response[i]

J_aug = Q(0)
J_aug_colors = Q(0)
root_hit_bound = Q(0)
cycle_instances = 0
color_cases = 0
for a,b in product(fk,repeat=2):
    _,groups_a,labels_a,mass_a,pa = a
    _,groups_b,labels_b,mass_b,pb = b
    n_a,n_b = len(groups_a),len(groups_b)
    for _,sites,mask_prob in masks:
        links = [(labels_a[i],n_a+labels_b[i]) for i in sites]
        conn_groups,cl = components(n_a+n_b,links)
        if len(set(links)) > n_a+n_b-len(conn_groups):
            cycle_instances += 1
        geom = sum(mass_a[k]**2*mass_b[l]**2
                   for k in range(n_a) for l in range(n_b)
                   if cl[k] == cl[n_a+l])/C**2
        J_aug += pa*pb*mask_prob*geom

        # Independent reconstruction by posterior atoms of cluster colors.
        atom_prob, atom_num = defaultdict(Q),defaultdict(Q)
        color_prob = Q(1,2**(n_a+n_b))
        for colors in product((-1,1),repeat=n_a+n_b):
            answer = tuple(colors[labels_a[i]]*
                           colors[n_a+labels_b[i]] for i in sites)
            xa = sum(mass_a[k]*colors[k] for k in range(n_a))
            xb = sum(mass_b[l]*colors[n_a+l] for l in range(n_b))
            atom_prob[answer] += color_prob
            atom_num[answer] += color_prob*xa*xb/C
        energy = sum(atom_num[v]**2/p for v,p in atom_prob.items())
        assert energy == geom
        J_aug_colors += pa*pb*mask_prob*energy
        color_cases += 1

        # Both marked source clusters must touch the realized pin set.
        touch_a = sum(mass_a[k]**2 for k,g in enumerate(groups_a)
                      if any(i in g for i in sites))/C
        touch_b = sum(mass_b[l]**2 for l,g in enumerate(groups_b)
                      if any(i in g for i in sites))/C
        root_hit_bound += pa*pb*mask_prob*touch_a*touch_b

assert J_erase <= J_aug <= root_hit_bound <= 1
assert J_aug_colors == J_aug and cycle_instances > 0

# Collapse only actual repeated-site erasure flags; no new latent bit.
site_p = [1-prod(1-r for x,r in zip(COPY_SITES,REL) if x==i)
          for i in range(N)]
hit_union_bound = (sum(p*z for p,z in zip(site_p,zeta))**2
                  +sum(p*(1-p)*z*z for p,z in zip(site_p,zeta)))
assert root_hit_bound <= hit_union_bound

# Single exact q bit: original and FK-enhanced energies have distinct source
# factors. No inverse probability or posterior normalizer is omitted.
singletons = []
for i in range(N):
    exact = hard_energy((i,))
    assert exact == s_response[i]**2
    fk_exact = sum(pa*pb*ma[la[i]]**2*mb[lb[i]]**2/C**2
                   for _,_,la,ma,pa in fk for _,_,lb,mb,pb in fk)
    assert fk_exact == zeta[i]**2
    singletons.append({"site":i,"original":str(exact),
                       "enhanced":str(fk_exact),
                       "strict_enhancement":bool(fk_exact>exact)})

# The exact local BMS gain identity under a nonzero prior mean and a
# nonbinary target represented by its conditional covariance.
gain_cases = []
for mean in (Q(-3,5),Q(0),Q(2,3)):
    covariance = Q(2,7)
    for bias in (Q(1,4),Q(2,3),Q(1)):
        exact = covariance**2*bias**2/(1-mean**2*bias**2)
        bec = bias**2*covariance**2/(1-mean**2)
        assert exact <= bec
        gain_cases.append({"mean":str(mean),"bias":str(bias),
                           "gain":str(exact),"erasure_upper":str(bec)})

out = {
 "purpose":"Fresh exact rational development check; not a proof or scale experiment.",
 "graph":"connected nearest-neighbor cubic plaquette with four edges",
 "tanh_couplings":[str(x) for x in TANH_J],
 "source":[str(x) for x in W],
 "copy_sites":COPY_SITES,
 "copy_biases":[str(x) for x in BIASES],
 "copy_reliabilities":[str(x) for x in REL],
 "grouped_erasure_probabilities":[str(x) for x in site_p],
 "original_C":str(C),
 "original_spin_response_s":[str(x) for x in s_response],
 "source_squared_cluster_occupation_zeta":[str(x) for x in zeta],
 "energies":{
     "actual_noisy":str(J_noisy),"actual_erasure":str(J_erase),
     "fk_enhanced_exact":str(J_aug),
     "both_source_roots_hit_exact":str(root_hit_bound),
     "root_hit_union_upper":str(hit_union_bound)},
 "decimal_display_only":{
     "actual_noisy":float(J_noisy),"actual_erasure":float(J_erase),
     "fk_enhanced":float(J_aug),"both_roots_hit":float(root_hit_bound)},
 "counts":{"spin_configurations":len(SPINS),"overlap_configurations":len(qp),
           "noisy_positive_atoms":noisy_atoms,"positive_copy_masks":len(masks),
           "fk_configurations":len(fk),
           "cluster_color_posterior_instances":color_cases,
           "incidence_cycle_instances":cycle_instances,
           "local_gain_cases":len(gain_cases)},
 "singleton_loss":singletons,
 "local_gain_cases":gain_cases,
 "all_assertions_pass":True
}
dest=Path(__file__).with_suffix(".json")
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"output":str(dest),"all_assertions_pass":True,
                  "counts":out["counts"],
                  "energies":out["decimal_display_only"]},indent=2))

