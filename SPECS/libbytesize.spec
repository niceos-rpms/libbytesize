Name:           libbytesize
Version:        2.12
Release:        1%{?dist}
Summary:        Library for working with data sizes in bytes
Summary(ru):    Библиотека для работы с размерами данных в байтах

License:        LGPL-2.1-or-later
URL:            https://github.com/storaged-project/libbytesize
Source0:        https://github.com/storaged-project/libbytesize/releases/download/%{version}/libbytesize-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  pcre2-devel
BuildRequires:  python3

%description
libbytesize provides a convenient API for working with data sizes. It supports
multiple units and formats, allowing applications to parse, convert, and format
sizes in a human-friendly way.

%description -l ru
Библиотека libbytesize предоставляет удобный API для работы с размерами данных в
байтах, поддерживая различные единицы измерения и форматы. Она позволяет легко
разбирать, конвертировать и отображать размеры в удобном для пользователя виде.

%package devel
Summary:        Development files for the libbytesize library
Summary(ru):    Файлы разработки для библиотеки libbytesize
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains headers, linkable library symlinks, pkg-config metadata,
and GTK-Doc HTML documentation for developing with libbytesize.

%description -l ru -n %{name}-devel
Подпакет devel содержит заголовочные файлы, библиотеки для линковки, метаданные
pkg-config и HTML-документацию GTK-Doc, необходимые для разработки с libbytesize.

%package python3
Summary:        Python 3 library for working with units of data size
Summary(ru):    Python 3 библиотека для работы с единицами измерения размеров данных
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       python3-bytesize = %{version}-%{release}

%description python3
Python bindings for libbytesize that provide size parsing/formatting utilities.

%description -l ru python3
Python-привязки для libbytesize, предоставляющие утилиты для разбора и форматирования
размеров данных.

%prep
%autosetup -n libbytesize-%{version}

%build
%configure --prefix=/usr
%make_build

%install
%make_install

%ldconfig_scriptlets

%files
%{_bindir}/bscalc
%attr(0755,root,root) %{_libdir}/libbytesize.so.*
%{_mandir}/man1/bscalc.1.gz
%{_datadir}/locale/*/LC_MESSAGES/libbytesize.mo

%files devel
%{_includedir}/bytesize
%{_libdir}/libbytesize.so
%{_libdir}/pkgconfig/bytesize.pc
%{_datadir}/gtk-doc/html/libbytesize/*

%files python3
%{_libdir}/python3*/site-packages/bytesize

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
