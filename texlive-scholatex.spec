%global tl_name scholatex
%global tl_revision 79588

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.5
Release:	%{tl_revision}.1
Summary:	A tag-based language for print-ready teaching worksheets, built on LuaLaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/scholatex
License:	gpl3+
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/scholatex.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/scholatex.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
scholatex is a LuaLaTeX document class for teachers who need print-ready
worksheets without writing LaTeX. The author writes a single .tex file
in a compact, readable tag language; the class translates it to LaTeX at
compile time and produces output of full LaTeX quality.

