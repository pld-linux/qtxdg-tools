#
# Conditional build:
#
%define         qtver           6.6.0

Summary:	User tools for libqtxdg
Summary(pl.UTF-8):	Narzędzia użytkownika dla libqtxdg
Name:		qtxdg-tools
Version:	4.5.0
Release:	1
License:	LGPL-2.0-or-later
URL:		https://lxqt-project.org/
Source0:	https://github.com/lxqt/qtxdg-tools/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	7e2cec3d8ba16f4c0dc8fe65f7d47221
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	Qt6DBus-devel >= %{qtver}
BuildRequires:	Qt6Gui-devel >= %{qtver}
BuildRequires:	Qt6Widgets-devel >= %{qtver}
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	cmake >= 3.18.0
BuildRequires:	libglvnd-libGL-devel
BuildRequires:	libqtxdg-devel >= 4.5.0
BuildRequires:	lxqt-build-tools >= 2.5.0

%description
User tools for libqtxdg.

%description -l pl.UTF-8
Narzędzia użytkownika dla libqtxdg.

%prep
%setup -q

%build
%cmake -B build

%{__make} -C build

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
        DESTDIR=$RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/qtxdg-mat
%{_datadir}/cmake/qtxdg-tools/

%clean
rm -rf $RPM_BUILD_ROOT
