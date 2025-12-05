Name:		sigrok-cli
Version:	0.7.2
Release:	1
Summary:	A command-line tool which provides basic sigrok functionality from the command-line
URL:		http://www.sigrok.org
License:	GPL-3.0-or-later
Group:		Productivity/Scientific
Source0:	https://sigrok.org/download/source/%{name}/%{name}-%{version}.tar.gz

BuildRequires:	autoconf automake slibtool
BuildRequires:	make
BuildRequires:	pkgconfig
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(libsigrok)		>= 0.5.0
BuildRequires:	pkgconfig(libsigrokdecode)	>= 0.5.0

%description
The sigrok project aims at creating a portable, cross-platform,
Free/Libre/Open-Source signal analysis software suite that supports various
device types (such as logic analyzers, oscilloscopes, multimeters, and more).

%{name} is a command-line tool written in C, which uses both libsigrok
and libsigrokdecode to provide the basic sigrok functionality from the
command-line. Among other things, it's useful for scripting purposes.

%prep
%autosetup -p1

%build
%configure
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -exec rm -f {} ';'

%files
%license COPYING
%doc NEWS README
%{_mandir}/man1/%{name}.1*
%{_bindir}/%{name}
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
%{_datadir}/applications/org.sigrok.%{name}.desktop
