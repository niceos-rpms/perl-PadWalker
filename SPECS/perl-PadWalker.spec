Name:           perl-PadWalker
Version:        2.5
Release:        1%{?dist}

Summary:        Play with other people's lexical variables
Summary(ru):    Доступ к чужим лексическим переменным (XS)

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/PadWalker
Source0:        https://cpan.metacpan.org/authors/id/R/RO/ROBIN/PadWalker-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: XS-модуль → архитектурно-зависимый пакет.
# EN: XS module → architecture-dependent package.
BuildArch:      %{_target_cpu}

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(ExtUtils::MakeMaker)

BuildRequires:  perl(DynaLoader)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)

BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(warnings)

Requires:       perl(DynaLoader)

%description
PadWalker is a module that allows you to inspect (and even change!) lexical
variables in any subroutine that called you. It will only show those variables
that are in scope at the point of the call.

%description -l ru
PadWalker — модуль, который позволяет инспектировать (и даже изменять)
лексические переменные в любой подпрограмме, которая вас вызвала. Он показывает
только те переменные, которые находятся в области видимости на момент вызова.

%prep
%autosetup -n PadWalker-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1 \
    OPTIMIZE="%{optflags}"
%make_build

%install
rm -rf %{buildroot}
%{__make} pure_install DESTDIR=%{buildroot}


%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 2.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
