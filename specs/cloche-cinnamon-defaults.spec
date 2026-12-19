Name:           cloche-cinnamon-defaults
Version:        45.0
Release:        %{?build_timestamp}%{!?build_timestamp:1}%{?dist}
Summary:        Cinnamon defaults for Cloche
License:        Apache-2.0
URL:            https://github.com/cloche-project/cloche-standard
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Requires:       cinnamon
Requires:       lightdm
Requires:       slick-greeter
Requires:       mint-y-theme
Requires:       mint-y-icons
Requires:       python3
Requires:       cloche-common
Requires:       cloche-wallpapers-1
Requires:       redhat-text-fonts
Requires:       redhat-mono-fonts

%description
System-wide Cinnamon settings for Cloche, styled after the Cloche Plasma desktop: one bottom panel with
the Cloche menu, pinned apps and tray; dark theme with a teal accent; Red Hat fonts; the Cloche-Default
wallpaper; the Slick login screen to match; Cinnamon on Wayland as the default session. Turns on the
animations Cinnamon ships disabled (menu, window thumbnails, blur when peeking at the desktop).

%prep
%setup -q

%install
install -Dm644 usr/share/glib-2.0/schemas/zz_cloche-cinnamon.gschema.override \
    %{buildroot}%{_datadir}/glib-2.0/schemas/zz_cloche-cinnamon.gschema.override
install -Dm755 usr/libexec/cloche-cinnamon-spice-defaults \
    %{buildroot}%{_libexecdir}/cloche-cinnamon-spice-defaults
install -Dm644 etc/lightdm/lightdm.conf.d/50-cloche-cinnamon.conf \
    %{buildroot}%{_sysconfdir}/lightdm/lightdm.conf.d/50-cloche-cinnamon.conf
install -Dm644 usr/lib/tmpfiles.d/cloche-lightdm.conf %{buildroot}%{_prefix}/lib/tmpfiles.d/cloche-lightdm.conf

# Applet defaults live in files owned by cinnamon: reapply whenever cinnamon is installed or updated.
%triggerin -- cinnamon
%{_libexecdir}/cloche-cinnamon-spice-defaults || :

%posttrans
glib-compile-schemas %{_datadir}/glib-2.0/schemas &>/dev/null || :

%postun
glib-compile-schemas %{_datadir}/glib-2.0/schemas &>/dev/null || :

%files
%{_datadir}/glib-2.0/schemas/zz_cloche-cinnamon.gschema.override
%{_libexecdir}/cloche-cinnamon-spice-defaults
%config(noreplace) %{_sysconfdir}/lightdm/lightdm.conf.d/50-cloche-cinnamon.conf
%{_prefix}/lib/tmpfiles.d/cloche-lightdm.conf
