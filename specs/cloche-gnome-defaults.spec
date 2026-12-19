Name:           cloche-gnome-defaults
Version:        45.0
Release:        %{?build_timestamp}%{!?build_timestamp:1}%{?dist}
Summary:        GNOME defaults and dconf settings for Cloche
License:        Apache-2.0
URL:            https://github.com/cloche-project/cloche-standard
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Requires:       dconf
Requires:       gnome-shell
Requires:       gtk3
Requires:       gtk4
Requires:       python3-gobject-base
Requires:       gnome-shell-extension-dash-to-panel
Requires:       gnome-shell-extension-dash-to-dock
Requires:       cloche-wallpapers-1
Requires:       cloche-common
Requires:       gnome-shell-extension-blur-my-shell
Requires:       gnome-shell-extension-caffeine
Requires:       redhat-text-fonts
Requires:       redhat-mono-fonts

%description
System-wide GNOME settings and GTK theme configuration for Cloche.
Also sets every monitor to full RGB range at login (mutter 49 and later).

%prep
%setup -q

%install
install -Dm644 etc/dconf/db/local.d/00-cloche-gnome \
    %{buildroot}/etc/dconf/db/local.d/00-cloche-gnome
install -Dm644 etc/xdg/autostart/cloche-templates.desktop \
    %{buildroot}/etc/xdg/autostart/cloche-templates.desktop
install -Dm644 etc/xdg/autostart/cloche-display-defaults.desktop \
    %{buildroot}/etc/xdg/autostart/cloche-display-defaults.desktop
install -Dm755 usr/libexec/cloche-display-defaults-gnome \
    %{buildroot}%{_libexecdir}/cloche-display-defaults-gnome
install -Dm644 usr/share/icons/breeze/places/cloche-symbolic-current.svg \
    %{buildroot}/usr/share/icons/breeze/places/cloche-symbolic-current.svg
mkdir -p %{buildroot}/etc/skel/.config
cp -r etc/skel/.config/gtk-3.0 %{buildroot}/etc/skel/.config/
cp -r etc/skel/.config/gtk-4.0 %{buildroot}/etc/skel/.config/

%post
if ! grep -q "system-db:local" /etc/dconf/profile/user 2>/dev/null; then
    echo -e "user-db:user\nsystem-db:local" > /etc/dconf/profile/user
fi
dconf update

%postun
dconf update

%files
/etc/dconf/db/local.d/00-cloche-gnome
/etc/xdg/autostart/cloche-templates.desktop
/etc/xdg/autostart/cloche-display-defaults.desktop
%{_libexecdir}/cloche-display-defaults-gnome
/usr/share/icons/breeze/places/cloche-symbolic-current.svg
%dir /etc/skel/.config/gtk-3.0
/etc/skel/.config/gtk-3.0/
%dir /etc/skel/.config/gtk-4.0
/etc/skel/.config/gtk-4.0/