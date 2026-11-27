#
# Conditional build:
%bcond_without	tests	# do not perform "make test"
#
Summary:	Examines C/C++ source code for security flaws
Summary(pl.UTF-8):	Wyszukiwarka zagrożeń bezpieczeństwa w kodzie C/C++
Name:		flawfinder
Version:	2.0.20
Release:	1
License:	GPL v2+
Group:		Development/Tools
Source0:	https://dwheeler.com/flawfinder/%{name}-%{version}.tar.gz
# Source0-md5:	f580d40c80a89a8dfcb19cd27061cc01
URL:		https://dwheeler.com/flawfinder/
BuildRequires:	ghostscript
BuildRequires:	ghostscript-fonts-std
BuildRequires:	man-db
%{?with_tests:BuildRequires:	python3}
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Flawfinder scans through C/C++ source code, finding potentially
dangerous code. It's released under the GNU General Public License
(GPL).

%description -l pl.UTF-8
Flawfinder przeszukuje kod źródłowy C/C++, znajdując potencjalnie
niebezpieczne fragmenty.

%prep
%setup -q

# upstream uses "env python3"
%{__sed} -i -e '1s,^#!.*python3,#!%{__python3},' flawfinder.py

%build
%{__make}

%if %{with tests}
%{__make} test
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_bindir},%{_mandir}/man1}

install flawfinder.py $RPM_BUILD_ROOT%{_bindir}/flawfinder
install flawfinder.1 $RPM_BUILD_ROOT%{_mandir}/man1

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc ChangeLog README.md flawfinder.pdf
%attr(755,root,root) %{_bindir}/flawfinder
%{_mandir}/man1/*
