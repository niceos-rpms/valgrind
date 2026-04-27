%global security_hardening none

Name:           valgrind
Version:        3.24.0
Release:        1%{?dist}
Summary:        A tool for detecting errors in programs
Summary(ru):    Инструмент для выявления ошибок в программах

License:        GPL-2.0-or-later
URL:            http://valgrind.org
Source0:        http://sourceware.org/pub/valgrind/valgrind-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  pkg-config
BuildRequires:  sed

Provides:       valgrind-devel = %{version}-%{release}
Provides:       valgrind-openmpi = %{version}-%{release}

%description
Valgrind is a suite of debugging and profiling tools that helps detect memory
errors, resource leaks, and threading issues in programs. It is commonly used
to analyze C and C++ applications and provides detailed reports to simplify
diagnosing and fixing problems.

%description -l ru
Valgrind — набор инструментов для отладки и профилирования, помогающий
обнаруживать ошибки работы с памятью, утечки ресурсов и проблемы многопоточности
в программах. Обычно используется для анализа приложений на C и C++ и формирует
подробные отчёты, упрощающие поиск и исправление ошибок.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
# RU: Убираем SSP для preload-библиотек Valgrind (требуется для успешной линковки с -nodefaultlibs).
# EN: Disable SSP for Valgrind preload libraries (needed for successful linking with -nodefaultlibs).
export CFLAGS="%{optflags} -fno-stack-protector"
export CXXFLAGS="%{optflags} -fno-stack-protector"
%configure
%{__make} %{?_smp_mflags}

%install
%{__make} %{?_smp_mflags} DESTDIR=%{buildroot} install

%check
%{__make} %{?_smp_mflags} -k check

%files
%{_bindir}/*
%{_includedir}/valgrind
%{_libdir}/pkgconfig/*
%{_libdir}/valgrind
%{_libexecdir}/*
%{_mandir}/*/*
%{_datadir}/doc/valgrind/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.24.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
