\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{ems-icm}[2022/06/13 v1.8 EMS ICM document class]
%%
%% v1.8 new frontpage footer and \DeclareBoolOption{preliminary}

\RequirePackage{iftex}
\ifluatex\else
	\RequirePackage[T1]{fontenc}
	\RequirePackage[utf8]{inputenc}
\fi

%%% patch commands
\RequirePackage{xpatch}
\newcommand*\icm@warnpatch[1]{\ClassWarning{ems-icm}{Failed to patch #1.}}

\RequirePackage{kvoptions}
\SetupKeyvalOptions{ family = icm, prefix = @icm@ }
\DeclareBoolOption{preliminary}
\DeclareStringOption[british]{lang}
\DeclareStringOption[submission]{mode}
\RequirePackage{pdftexcmds}
\newcommand*\icm@check[2]{%
	\ifnum\pdf@strcmp{\@nameuse{@icm@#1}}{\unexpanded{#2}}=0 %
		\expandafter\@firstoftwo
	\else
		\expandafter\@secondoftwo
	\fi
}
\ProcessKeyvalOptions*

\newdimen\icm@grid
\global\icm@grid 7\p@\relax
\newdimen\icm@tab
\global\icm@tab 12mm\relax
\newcommand*\icm@leftskiplist{%
	\list{}{%
		\leftmargin 2\icm@tab
		\itemsep\z@ \parsep\z@ \partopsep\z@ \topsep\z@
		\listparindent \parindent
% 		\let\fullwidthdisplay\relax
	}%
	\item\relax
}

%%% font size
\renewcommand*\normalsize{%
	\@setfontsize\normalsize\@xpt{2\icm@grid}%
	\abovedisplayskip \icm@grid \@plus.5\icm@grid \@minus.5\icm@grid
	\belowdisplayskip \abovedisplayskip
	\abovedisplayshortskip \z@ \@plus\icm@grid
	\belowdisplayshortskip \icm@grid \@plus.5\icm@grid \@minus.5\icm@grid
}
\normalsize
\newcommand*\small{%
	\@setfontsize\small{8}{11}%
	\abovedisplayskip 5\p@ \@plus\p@ \@minus2\p@
	\belowdisplayskip \abovedisplayskip
	\abovedisplayshortskip \z@ \@plus3\p@
	\belowdisplayshortskip 5\p@ \@plus\p@ \@minus2\p@
}
\let\footnotesize\small
\icm@check{mode}{submission}{
	\newcommand*\citesize{\@setfontsize\citesize{8}{2\icm@grid}}
	\newcommand*\scriptsize{\@setfontsize\scriptsize{7}{9}}
}{
	\newcommand*\citesize{\@setfontsize\citesize{7}{2\icm@grid}}
	\newcommand*\scriptsize{\@setfontsize\scriptsize{6}{9}}
}
\let\tiny\scriptsize

\newcommand*\large{\@setfontsize\large{15}{2.5\icm@grid}}
\let\Large\large
\let\LARGE\large
\newcommand*\huge{\@setfontsize\huge{4\icm@grid}{4\icm@grid}}
\let\Huge\huge

%%% text fonts
%%% TeX Gyre Termes (Times) and Heros (Helvetica)
\ifluatex
	\AtBeginDocument{\tracinglostchars\tw@ \check@mathfonts}
	\RequirePackage[no-math, silent]{fontspec}
	\setmainfont{TeX Gyre Termes}
	\setsansfont{TeX Gyre Heros}[Scale = MatchLowercase]
	\setmonofont{TeX Gyre Cursor}[Scale = 0.95]
	\icm@check{mode}{submission}{
		\newfontface\instface{TeX Gyre Heros Bold}[
			LetterSpace = 1,
			Ligatures = TeX,
			Scale = MatchUppercase
		]
	}{\newfontface\instface{Institut}[Ligatures = TeX]}
\else
	\RequirePackage[tighter]{newtxtext}
	\icm@check{mode}{submission}{}{
		\ClassWarning{ems-icm}{Typesetting should be done with LuaTeX.}
	}
	\DeclareRobustCommand\instface{\sffamily\upshape\bfseries}
\fi

%%% page layout
\paperwidth 170mm\relax
\paperheight 240mm\relax
\RequirePackage{geometry}
\geometry{
	asymmetric,
	footskip = 4\icm@grid,
	headheight = 2\icm@grid,
	hmarginratio = {1:1},
	includefoot = false,
	includehead = false,
	lines = 42,
	marginparsep = 1em,
	marginparwidth = 12mm,
	nohead,
	textwidth = 128mm,
	top = 12mm,
	twoside
}
\icm@check{mode}{work}{\geometry{ showframe }\overfullrule 1em\relax}{}
\RequirePackage{indentfirst}
\raggedbottom
\parindent \icm@tab
\smallskipamount \icm@grid\relax
\medskipamount 2\icm@grid\relax
\bigskipamount 4\icm@grid\relax

%%% footer
\newcommand*\authormark[1]{\gdef\@authormark{#1}}
\newcommand*\titlemark[1]{\gdef\@titlemark{#1}}
\newcommand*\icm@foot[2]{%
	\scriptsize \instface
	\vbox to \ht\strutbox{\strut \smash{\hb@xt@\icm@tab{#1\hfil}{#2}}\vss}%
}
\newcommand*\ps@default{%
	\let\@evenhead\@empty
	\let\@oddhead\@empty
	\def\@evenfoot{\icm@foot{\thepage}{\leftmark}}%
	\def\@oddfoot{\icm@foot{\thepage}{\rightmark}}%
}
\pagestyle{default}
\pagenumbering{arabic}

%%% section
\setcounter{secnumdepth}{3}
\newcounter{section}
\newcounter{subsection}[section]
\newcounter{subsubsection}[subsection]
\newcounter{paragraph}[subsubsection]
\renewcommand*\thesection{\@arabic\c@section}
\renewcommand*\thesubsection{\thesection.\@arabic\c@subsection}
\renewcommand*\thesubsubsection{\thesubsection.\@arabic\c@subsubsection}
\renewcommand*\theparagraph{\thesubsubsection.\@arabic\c@paragraph}

\renewcommand*\@seccntformat[1]{\csuse{the#1}.\space}
\xpatchcmd\@sect
	{\@hangfrom{\hskip #3\relax\@svsec}}
	{\hskip #3\relax\@svsec}
	{}{\icm@warnpatch{@sect}}
\newcommand*\section{%
	\@startsection{section}{1}{\z@}{-4\icm@grid \@minus-1sp}{1sp}%
		{\raggedright\leftskip\icm@tab\normalfont\normalsize\instface}%
}
\newcommand*\subsection{%
	\@startsection{subsection}{2}{\z@}{-2\icm@grid \@minus-1sp}{1sp}%
		{\raggedright\leftskip\icm@tab\normalfont\bfseries\boldmath}%
}
\newcommand*\subsubsection{%
	\@startsection{subsubsection}{3}{\z@}{-2\icm@grid \@minus-1sp}{1sp}%
		{\raggedright\leftskip\icm@tab\normalfont\bfseries\boldmath}%
}
\newcommand*\icm@runinformat[1]{#1\@addpunct{.}}
\newcommand*\paragraph{%
	\@startsection{paragraph}{4}{\z@}{\icm@grid}{-.5em}%
		{\normalfont\bfseries\boldmath\icm@runinformat}%
}

%%% title page
\newcommand*\ps@titlepage{%
	\let\@oddhead\@empty
	\let\@evenhead\@empty
	\def\icm@textbox##1##2{\hb@xt@##1{\vbox{\vss
		\fontsize{6}{8}\selectfont ##2\par
	}\hss}}%
	\def\@oddfoot{%
		\lower.5\p@\hb@xt@60mm{\IfFileExists{icm-logo-final.pdf}{%
			\includegraphics[height = 20.6\p@]{icm-logo-final.pdf}\hfil
		}{}}%
        \if@icm@preliminary
			\icm@textbox{62mm}{%
                \textcopyright\,\icm@copyrightyear\space
					International Mathematical Union\\				
               Preliminary version, to appear in Proc. Int. Cong. Math. 2022, Vol.\,\icm@volume.\\
DOI \icm@doi%
			}%
		\else%
			\icm@textbox{47mm}{%
				\textcopyright\,\icm@copyrightyear\space
					International Mathematical Union\\
				Proc.\,Int.\,Cong.\,Math. 2022, Vol.\,\icm@volume,\space
					pp.\,\icm@FirstPage--\zref@extract{LastPage}{page}\\
				DOI \icm@doi
			}%
			\icm@textbox{15mm}{%
				Published by EMS Press\\
				and licensed under\\
				a~\href{https://creativecommons.org/licenses/by/4.0/}{CC BY 4.0} license%
			}%
		\fi\hfil
	}%
	\let\@evenfoot\@oddfoot
}
\newbox\icm@box@abstract
\newenvironment{abstract}{%
	\global\setbox\icm@box@abstract\color@vbox
		\normalcolor
		\RaggedRight
		{\instface\abstractname}\par\nobreak
		\ignorespaces
}{\strut\par\color@endbox}
\newcommand*\icm@affilnameformat[1]{%
	\par \vskip2\icm@grid
	\hskip\icm@tab {\instface\csuse{icm@affil#1name}}\par\nobreak
}
\newcommand*\maketitle{%
	%%% footer
	\thispagestyle{titlepage}%
	\begingroup
		\global\@topnum \z@
		\raggedright \instface
		%%% title
		\begingroup
			\vrule \@width\z@ \@height\dimexpr2\icm@grid+\topskip\relax
			\huge\instface\boldmath\strut\@title\strut\par
			\icm@check{mode}{print}{}{\hypersetup{pdftitle = \@title}}%
		\endgroup
		%%% author
		\ifx\icm@authlist\@empty\else
			\vrule \@width\z@ \@height3\icm@grid\relax
			\begingroup
				\large \icm@authlist
				\ifx\@appendixauthor\@undefined\else
					\par (with an appendix by \@appendixauthor)%
				\fi
				\strut\par
				\icm@check{mode}{print}{}{%
					\hypersetup{pdfauthor = \icm@authlist}%
				}%
			\endgroup
		\fi
		%%% heading
		\markboth{%
			\ifx\@authormark\@undefined
				\ifx\icm@authlist@abbr\@empty\else\icm@authlist@abbr\fi
			\else
				\@authormark
			\fi
		}{%
			\ifx\@titlemark\@undefined
				{\def\\{\space\ignorespaces}\@title}%
			\else
				\@titlemark
			\fi
		}%
	\endgroup
	\vfill
	%\vskip2\icm@grid
	%%% dedication
	\ifx\icm@dedication\@undefined\else
		\begingroup
			\raggedright\itshape
			\strut\icm@dedication\strut\par
		\endgroup
	\fi
	%%% abstract
	\ifvoid\icm@box@abstract\else
		\vskip2\icm@grid
		\noindent\unvbox\icm@box@abstract\par
	\fi
	%%% classification
	\ifx\icm@classification\@undefined\else
		\begingroup
			\vskip\icm@grid
			\raggedright
			\strut{\instface Mathematics Subject Classification 2020}\par
			\icm@classification\par
		\endgroup
	\fi
	%%% keywords
	\ifx\icm@keywords\@undefined\else
		\begingroup
			\vskip\icm@grid
			\raggedright
			\strut{\instface Keywords}\par
			\icm@keywords\par
		\endgroup
	\fi
	\vskip4\icm@grid
	\newpage
}

%%% table of contents
\setcounter{tocdepth}{1}
\newcommand*\tableofcontents{%
	%%% skip Contents in contents
	\addtocontents{toc}{\protect\instface}%
	{\instface\contentsname}\par
	\@starttoc{toc}%
	\AtEndDocument{\addtocontents{toc}{\normalfont}}%
}
%%% important dot after section number
\xpatchcmd\@sect%
	{\numberline{\csname the#1\endcsname}}%
	{\numberline{\csuse{the#1}.}}%
	{}{\icm@warnpatch{@sect}}
\xpatchcmd\@sect%
	{\numberline{\csname the#1\endcsname}}%
	{\numberline{\csuse{the#1}.}}%
	{}{\icm@warnpatch{@sect}}
\newcommand*\icm@tocline[3]{%
	\ifnum #1>\c@tocdepth \else
		{\raggedright
			\leftskip \icm@tab\relax
			\parindent \icm@tab\relax \@afterindenttrue
			\interlinepenalty \@M
			\leavevmode
			\advance\leftskip #1\icm@tab
			\@tempdima 1.5em \multiply\@tempdima #1\relax
			\advance\leftskip \@tempdima
			\null\nobreak \hskip-\leftskip
			\hb@xt@\icm@tab{#3\hfil}\nobreak {#2}\par
		}%
	\fi
}
\newcommand*\l@section{\icm@tocline{1}}
\newcommand*\l@subsection{\icm@tocline{2}}
\newcommand*\l@subsubsection{\icm@tocline{3}}
\newcommand*\l@paragraph{\icm@tocline{4}}

%%% language and hyphenation
\RequirePackage[american, british, main = \@icm@lang, shorthands = off]{babel}
\lefthyphenmin \thr@@
\righthyphenmin \thr@@
\ifluatex\hyphenationmin 7\relax\fi
\renewcommand*\americanhyphenmins{33}
\renewcommand*\britishhyphenmins{33}
\emergencystretch .5em\relax
\gappto\raggedright{\lefthyphenmin3\righthyphenmin4\hfuzz.5em\relax}{}{}
\RequirePackage{ragged2e}
\gappto\RaggedRight{\lefthyphenmin3\righthyphenmin4\hfuzz.5em\relax}{}{}

\clubpenalty \@M
\widowpenalty \@M

\doublehyphendemerits 100000000\relax
\finalhyphendemerits \@M
\adjdemerits \@MM

%%% math
\thickmuskip 5mu \@plus\@ne mu \@minus\tw@ mu\relax
\medmuskip 4mu \@plus\@ne mu \@minus\@ne mu\relax
\thinmuskip \thr@@ mu \@plus\@ne mu \@minus\@ne mu\relax
\RequirePackage[tbtags]{amsmath}
\robustify\nobreakdash
% %%% ignore leftmargin in list (amsbook.cls)
% \newcommand*\fullwidthdisplay{\displayindent\z@ \displaywidth\columnwidth}
% \edef\@tempa{\noexpand\fullwidthdisplay\the\everydisplay}
% \everydisplay\expandafter{\@tempa}
%%% spacing in cases
\renewcommand*\env@cases{%
	\let\@ifnextchar\new@ifnextchar
	\left\lbrace
	\renewcommand*\arraystretch{1.2}%
	\normalbaselines
	\array{@{\,}l@{\quad}l@{}}%
}
\RequirePackage{amsthm}
%%% has to be after amsthm for \@addpunct
\frenchspacing
%%% overwrite default theorem styles
\newtheoremstyle{plain}
	{\icm@grid}{\icm@grid}
	{\itshape}{}{\bfseries}
	{\ifx\thmnote\@gobble\else\normalfont\fi.}
	{.5em}{}
\newtheoremstyle{definition}
	{\icm@grid}{\icm@grid}
	{\normalfont}{}{\bfseries}
	{\ifx\thmnote\@gobble\else\normalfont\fi.}
	{.5em}{}
\renewenvironment{proof}[1][\proofname]{\par
	\pushQED{\qed}%
	\normalfont
	\topsep \icm@grid
	\trivlist
	\item[\hskip\labelsep \itshape #1\@addpunct{.}]\ignorespaces
}{\popQED \endtrivlist \@endpefalse}
%%% qed symbol
\newbox\icm@qedbox
\AtBeginDocument{%
	\setbox\@tempboxa\hbox{X}%
	\setbox\icm@qedbox\hbox{%
		\vrule\@width\ht\@tempboxa \@height\ht\@tempboxa \@depth\z@
	}%
}
\renewcommand*\qedsymbol{\relax
	\ifmmode\copy\icm@qedbox\else\unhcopy\icm@qedbox\fi
}

%%% widecheck
%%% https://tex.stackexchange.com/q/44235/
\DeclareFontFamily{U}{mathx}{\hyphenchar\font45}
\DeclareFontShape{U}{mathx}{m}{n}{
	<5> <6> <7> <8> <9> <10> <10.95> <12> <14.4> <17.28> <20.74> <24.88>
	mathx10
}{}
\DeclareSymbolFont{mathx}{U}{mathx}{m}{n}
\DeclareFontSubstitution{U}{mathx}{m}{n}

%%% math font
\icm@check{mode}{submission}{
	\RequirePackage[varvw]{newtxmath}
	\ifluatex
		%%% newtxmath more or less assumes that the default encoding is T1 or OT1
		%%% https://newbedev.com/math-digits-are-in-cm-with-newtxmath-and-fontspec-lualatex-tex-live-2017
		\DeclareSymbolFont{operators}{OT1}{ntxtlf}{m}{n}
		\SetSymbolFont{operators}{bold}{OT1}{ntxtlf}{b}{n}
	\fi
	\DeclareMathAccent{\widecheck}{0}{mathx}{"71}
}{
	\RequirePackage[
		mtphrb, mtpfrak, mtpcal,
		straightbraces, subscriptcorrection
	]{mtpro2}[2009/1/30]
	%%% just two optical sizes for MTPro2
	\DeclareFontShape{LMP1}{mtt}{m}{it}{<-8> mt2mis <8-> mt2mit}{}
	\DeclareFontShape{LMP1}{mtt}{b}{it}{<-8> mt2bmis <8-> mt2bmit}{}
	\DeclareFontShape{LMP2}{mtt}{m}{n}{<-8> mt2sys <8-> mt2syt}%
		{\skewchar\font32}
	\DeclareFontShape{LMP2}{mtt}{b}{n}{<-8> mt2bsys <8-> mt2bsyt}%
		{\skewchar\font32}
	\DeclareFontShape{LMP2}{mtt}{eb}{n}{<-8> mt2hsys <8-> mt2hsyt}%
		{\skewchar\font32}
	\DeclareFontShape{U}{mtt}{b}{n}{<-8> mt2mbs <8-> mt2mbt}{}
	\DeclareFontShape{U}{mt2sya}{m}{n}{<-8> mt2syas <8-> mt2syat}{}
	\DeclareFontShape{U}{mt2sya}{b}{n}{<-8> mt2bsyas <8-> mt2bsyat}{}
	\DeclareFontShape{U}{mt2sya}{eb}{n}{<-8> mt2hsyas <8-> mt2hsyat}{}
	\robustify\widetilde
	%%% active character in math mode?
	%%% identify "S" in \mathcal with \altS
	\appto\MTPsetupScript{%
		\begingroup\lccode`~=`S\lowercase{\endgroup\def~{\MTP@S}}%
		\mathcode`S="8000%
	}{}{}
	\RequirePackage[mathscr]{eucal}
	\AtBeginDocument{
		\@ifpackageloaded{mathtools}{
			\let\overbrace\LaTeXoverbrace
			\let\underbrace\LaTeXunderbrace
		}{}
	}
}

%%% footnote
\RequirePackage[bottom]{footmisc}
\interfootnotelinepenalty \@M
\renewcommand\@makefntext[1]{%
	\nopagebreak\@nobreaktrue
	\icm@leftskiplist
		\strut \RaggedRight
		\llap{\hb@xt@\icm@tab{\citesize\instface\@thefnmark\hss}}#1%
	\endlist
}
\renewcommand*\footnoterule{%
	\kern-\dimexpr.5\icm@grid+.4\p@\relax
	\hrule \@width2\icm@tab
	\kern.5\icm@grid
}
\footnotesep \z@
\skip\footins 3\icm@grid \@plus\z@ \@minus\icm@grid

%%% list
\topsep 2\icm@grid
\leftmargini \icm@tab\relax
\labelsep .5em\relax
\ifluatex
	\newcommand*\labelitemi{\normalfont\textbullet}
\else
	\newcommand*\labelitemi{$\vcenter{\hbox{\small\textbullet}}$}
\fi
\newcommand*\labelitemii{\normalfont\bfseries\textendash}
\newcommand*\labelitemiii{\normalfont\textasteriskcentered}
\newcommand*\labelitemiv{\normalfont\textperiodcentered}
\newenvironment{description}{%
	\list{}{%
		\labelwidth \z@
		\itemindent -\leftmargin
		\let\makelabel\descriptionlabel
	}%
}{\endlist}
\RequirePackage[shortlabels]{enumitem}
\setlist{
	font = \upshape,
	itemsep = \icm@grid,
	leftmargin = \icm@tab,
	parsep = \z@,
	partopsep = 2\icm@grid,
	topsep = \icm@grid,
}
%%% align label left
\setlist[enumerate]{ left = \z@, align = left }
%%% align label with \parindent
\setlist[enumerate, 1]{ align = left, labelindent = \icm@tab, leftmargin = * }
\setlist[itemize]{ align = left, labelindent = \icm@tab, leftmargin = * }
\setlist[description]{ font = \mdseries }
\renewcommand*\theenumi{\@arabic\c@enumi}
\renewcommand*\theenumii{\@alph\c@enumii}
\renewcommand*\theenumiii{\@roman\c@enumiii}
\renewcommand*\theenumiv{\@Alph\c@enumiv}
\newcommand*\labelenumi{(\theenumi)}
\newcommand*\labelenumii{(\theenumii)}
\newcommand*\labelenumiii{(\theenumiii)}
\newcommand*\labelenumiv{(\theenumiv)}

%%% quote
\newenvironment{quote}%
	{\list{}{\leftmargin\icm@tab \RaggedRight \itshape}\item\relax}%
	{\endlist}

%%% float
\newcounter{figure}
\newcounter{table}
\renewcommand*\thefigure{\@arabic\c@figure}
\renewcommand*\thetable{\@arabic\c@table}
\def\fps@figure{tbp}
\def\fps@table{tbp}
\def\ftype@figure{1}
\def\ftype@table{2}
\def\ext@figure{lof}
\def\ext@table{lot}
\def\fnum@figure{\figurename\nobreakspace\thefigure}
\def\fnum@table{\tablename\nobreakspace\thetable}
\newenvironment{figure}{\@float{figure}}{\end@float}
\newenvironment{table}{\@float{table}}{\end@float}
\renewcommand*\floatpagefraction{.8}
\appto\@floatboxreset\centering{}{}
\floatsep 2\icm@grid \@plus\icm@grid \@minus\z@
\intextsep 4\icm@grid \@plus\icm@grid \@minus\icm@grid
\textfloatsep 6\icm@grid \@plus\icm@grid \@minus2\icm@grid
\@fptop \z@
\@fpsep \floatsep
\@fpbot \z@ \@plus 1fil
\RequirePackage{graphicx}
\RequirePackage{float}
\RequirePackage{caption}
\DeclareCaptionFont{instface}{\citesize\instface}
\captionsetup{
	font = small,
	justification = raggedright,
	labelfont = instface,
	labelsep = newline,
	position = bottom,
	singlelinecheck = false,
	skip = 11\p@
}
\newcommand*\setcaptionskip[1]{\captionsetup{skip = #1\abovecaptionskip}}
\arraycolsep 2\fontdimen2\font\relax
\tabcolsep 3\fontdimen2\font\relax
\arrayrulewidth .5bp
\doublerulesep 2\p@
\fboxsep 3\p@
\fboxrule \arrayrulewidth
\RequirePackage{array}
\RequirePackage{booktabs}
\defaultaddspace .5\icm@grid

%%% author (variant of authblk.sty)
\providecommand*\Authsep{, }
\providecommand*\Authand{ and }
\providecommand*\Authands{, and }
\providerobustcmd*\icm@corresplabel{\space{\normalfont (corresponding author)}}
\newcounter{authors}
\newif\ifnewaffil \newaffiltrue
\@namedef{@sep1}{}
\@namedef{@sep2}{\Authand}
\newcommand*\icm@authlist{}
\newcommand*\icm@authors{}
\newtoks\@temptokenb
\newcommand*\icm@authlist@abbr{}
\newcommand*\icm@authors@abbr{}
\newcommand*\emsauthor{\@ifstar\@emsauthor\@@emsauthor}
\newcommand*\@emsauthor{\let\icm@correspcheck\relax\@@@emsauthor}
\newcommand*\@@emsauthor{\let\icm@correspcheck\@undefined\@@@emsauthor}
\newcommand*\@@@emsauthor[3]{%
	\csxdef{icm@affil#1name}{#2\ifx\icm@correspcheck\relax\icm@corresplabel\fi}%
	\ifnum\c@authors >\@ne
		\@namedef{@sep\number\c@authors}{\Authsep}%
	\fi
	\refstepcounter{authors}%
	\begingroup
		\let\protect\@unexpandable@protect
		\@temptokena=\expandafter{\icm@authors}%
		\@temptokenb=\expandafter{\icm@authors@abbr}%
		{%
			\xdef\icm@author{#2}%
			\xdef\icm@author@abbr{#3}%
			\ifnewaffil
				\global\let\icm@las\@empty
				\gdef\icm@lasx{\protect\Authand}%
				\global\let\icm@as\@empty
				\xdef\icm@authors{\the\@temptokena}%
				\xdef\icm@authors@abbr{\the\@temptokenb}%
			\else
				\xdef\icm@authors{\the\@temptokena\icm@as\icm@au@str}%
				\xdef\icm@authors@abbr{\the\@temptokenb\icm@as\icm@au@str@abbr}%
				\global\let\icm@las\icm@lasx
				\gdef\icm@lasx{\protect\Authands}%
				\gdef\icm@as{\Authsep}%
			\fi
			\gdef\icm@au@str{#2}%
			\gdef\icm@au@str@abbr{#3}%
		}%
		\@temptokena=\expandafter{\icm@authlist}%
		\xdef\icm@authlist{%
			\the\@temptokena
			\protect\@nameuse{@sep\number\c@authors}#2%
		}%
		\@temptokenb=\expandafter{\icm@authlist@abbr}%
		\xdef\icm@authlist@abbr{%
			\the\@temptokenb
			\protect\@nameuse{@sep\number\c@authors}#3%
		}%
	\endgroup
	\ifnum\c@authors >\tw@
		\@namedef{@sep\number\c@authors}{\Authands}%
	\fi
	\newaffilfalse
}
%%% affiliation
\newcommand*\icm@affillist{}
%%% no page breaks for \\ (= \\*)
\DeclareRobustCommand\icm@affilcr{%
	\let\reserved@e\vadjust \let\reserved@f\nobreak \@xnewline
}
\newcommand*\emsaffil[2]{%
	\newaffiltrue
	\renewcommand*\email[1]{\unskip,\space\icm@email{##1}}%
	\begingroup
		\let\\\icm@affilcr
		\let\protect\@unexpandable@protect
		\@temptokena=\expandafter{\icm@authors}%
		{\xdef\icm@temp{#2}}%
		\xdef\icm@authors{\the\@temptokena\icm@las\icm@au@str\icm@temp}%
		\global\let\icm@las\@empty
		\global\let\icm@au@str\@empty
		{\xdef\icm@temp{#2}}%
		\@temptokena=\expandafter{\icm@affillist}%
		\xdef\icm@affillist{\the\@temptokena\icm@affilnameformat{#1}\icm@temp}%
	\endgroup
}

%%% metadata
\newcommand*\icm@newmeta[1]{%
	\@ifundefined{#1}{%
		\csdef{#1}##1{\csgdef{icm@#1}{\ignorespaces ##1}}%
	}{\PackageError{ems-icm}{Command #1 already defined.}{}}%
}
\icm@newmeta{copyrightyear}
\icm@newmeta{dedication}
\icm@newmeta{doinumber}
\icm@newmeta{doi}
\icm@newmeta{volume}
\icm@newmeta{keywords}
%%% defaults
\doinumber{?}
\doi{10.4171/ICM2022/\icm@doinumber}
\copyrightyear{\the\year}
\volume{?}
%
\newcommand*\classification[2][]{%
	\ifx\relax#1\relax
		\gdef\icm@classification{\ignorespaces #2}%
	\else
		\gdef\icm@classification{%
			Primary\nobreakspace\ignorespaces #2;\space
			Secondary\nobreakspace\ignorespaces #1}%
	\fi
}
%%% first page
\newcommand*\firstpage[1]{%
	\setcounter{page}{#1}%
	\xdef\icm@FirstPage{#1}%
	\ifodd\c@page
		\ClassWarning{ems-icm}{Articles should start on an even page.}%
	\fi
}
\firstpage{2}
%%% last page
\RequirePackage{zref-base}[2019/11/29]
\ifx\ZREF@base@ok Y\else\expandafter\endinput\fi
\zref@newlist{LastPage}
\newcommand*\icm@lastpage{%
	\if@filesw
		\begingroup
			\toks@\expandafter\expandafter\expandafter{%
				\expandafter\Z@L@main
				\Z@L@LastPage
			}%
			\expandafter\zref@wrapper@immediate\expandafter{%
				\expandafter\ZREF@label\expandafter{\the\toks@}{LastPage}%
			}%
		\endgroup
	\fi
}
\AtEndDocument{\icm@lastpage}

%%% appendix
\newcommand*\appendixauthor[2]{%
	\gdef\@appendixauthor{#1}%
	\gdef\@appendixauthor@abbr{#2}%
}
\newcommand*\appendixaffil[1]{\gdef\@appendixaffil{#1}}
\newcommand*\appendixsection[2][ \break (by \@appendixauthor)]{%
	\appendix \section{#2 #1}%
}
\newcommand*\appendix{\par
	\setcounter{section}{0}%
	\setcounter{subsection}{0}%
	\gdef\thesection{\@Alph\c@section}%
}

%%% funding
\providecommand*\fundingname{Funding}
\newenvironment{funding}[1][\fundingname]{%
	\par \addvspace{2\icm@grid}%
	\RaggedRight \emergencystretch1em\relax
	\hskip\icm@tab {\instface #1}\par\nobreak
}{\par}

%%% acknowledg(e)ment(s)
\providecommand*\ackname{Acknowledgements}
\addto\captionsamerican{\renewcommand*\ackname{Acknowledgments}}
\addto\captionsbritish{\renewcommand*\ackname{Acknowledgements}}
\newenvironment{ack}[1][\ackname]{%
	\par \addvspace{2\icm@grid}%
	\RaggedRight \emergencystretch1em\relax
	\hskip\icm@tab {\instface #1}\par\nobreak
}{\par}

%%% bibliography
\addto\captionsamerican{\renewcommand*\bibname{References}}
\addto\captionsbritish{\renewcommand*\bibname{References}}
\newenvironment{thebibliography}[1]{%
	\section*\bibname
	\list{{\instface\citesize\@biblabel{\@arabic\c@enumiv}\hfill}}{%
		\labelsep \z@
		\labelwidth \icm@tab
		\leftmargin \icm@tab
		\itemsep \z@
		\usecounter{enumiv}%
		\let\p@enumiv\@empty
		\renewcommand\theenumiv{\@arabic\c@enumiv}%
	}%
	\interlinepenalty \@M
	\RaggedRight \emergencystretch1em\relax
	\sfcode`\.\@m
}{%
	\def\@noitemerr{\@latex@warning{Empty `thebibliography' environment}}%
	\endlist
}
\RequirePackage{cite}
\renewcommand*\citedash{\hbox{--}\nobreak}
\renewcommand*\@cite[2]{%
	\leavevmode
	{%
		\instface\citesize
		\citeleft
		{%
			#1\if@tempswa\@safe@activesfalse\citemid{#2}\fi
			\spacefactor\@m
		}%
		\citeright
	}\@restore@auxhandle
}
\newcommand*\arxiv[1]{arXiv:\href{https://arxiv.org/abs/#1}{#1}}
\newcommand*\MR[1]{}
\newcommand*\Zbl[1]{}
%%% last page
\AtEndDocument{%
	\ifx\icm@affillist\@empty\else
		\RaggedRight\sloppy
		\icm@affillist\par
		\ifx\@appendixaffil\@undefined\else
			\par \vskip2\icm@grid
			\hskip\icm@tab
			{\instface\@appendixauthor}\par\nobreak
			\@appendixaffil
		\fi
	\fi
}

%%% color
\icm@check{mode}{print}{
	\RequirePackage[cmyk]{xcolor}
	\definecolorset{cmyk}{}{}{%
		blue, 1, 0.9, 0, 0;%
		red, 0, 0.9, 1, 0;%
		green, 1, 0.25, 1, 0.1;%
		yellow, 0, 0.3, 1, 0%
	}
}{
	\RequirePackage[rgb]{xcolor}
	\definecolorset{RGB}{}{}{%
		blue, 33, 64, 154;%
		red, 239, 65, 35;%
		green, 0, 127, 68;%
		yellow, 235, 185, 19%
	}
}

%%% hyperref
\RequirePackage[hyphens]{url}
%%% do not break http:// at colon
\patchcmd\UrlBreaks{\do\/}{}{}{\icm@warnpatch{UrlBreaks}}
\appto\UrlBigBreaks{\do\/}{}{}
\urlstyle{same}
\RequirePackage[pdfa, psdextra]{hyperref}
\ifluatex\else\hypersetup{pdfencoding = auto}\fi
\icm@check{mode}{print}{\hypersetup{draft, pdftrapped = false}}{
	\hypersetup{
		allcolors = blue, colorlinks,
		bookmarksdepth = 3, bookmarksnumbered
	}
}
\newcommand*\email[1]{\href{mailto:#1}{\mbox{#1}}}
\let\icm@email\email
%%% unnumbered sections in PDF bookmarks
%%% http://tex.stackexchange.com/q/33696/
\xpatchcmd\@startsection%
	{\@ssect{#3}{#4}{#5}{#6}}%
	{\@dblarg{\@sect{#1}{\@m}{#3}{#4}{#5}{#6}}}%
	{}{\icm@warnpatch{@startsection}}
\newcommand*\pdfmath[2]{\texorpdfstring{$#1$}{\$#2\$}}
\pdfstringdefDisableCommands{%
	\let\,\space
	\let\\\textbackslash
	\let\boldmath\relax
	\let\nobreakdash\relax
	\let\sb\textunderscore
	\let\sp\textasciicircum
}

%%% references always upright
%%% http://tex.stackexchange.com/q/407419/
\catcode`#=12
\AtBeginDocument{%
	\patchcmd\@setref%
		{\expandafter\Hy@setref@link#1\@empty\@empty\@nil{#2}}%
		{\textup{\expandafter\Hy@setref@link#1\@empty\@empty\@nil{#2}}}%
		{}{\icm@warnpatch{@setref}}%
	\renewcommand*\p@equation{\expandafter\upshape}%
}
\catcode`#=6
\patchcmd\real@setref%
	{\expandafter#2#1}%
	{\textup{\expandafter#2#1}}%
	{}{\icm@warnpatch{real@setref}}

\endinput
