Name:           cloche-kde-defaults
Version:        45.0
Release:        %{?build_timestamp}%{!?build_timestamp:1}%{?dist}
Summary:        KDE Plasma defaults and configuration for Cloche
License:        Apache-2.0
URL:            https://github.com/cloche-project/cloche-standard
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       plasma-desktop
Requires:       konsole
Requires:       /usr/bin/kscreen-doctor
Requires:       python3
Requires:       plasma-applet-appgrid
Requires:       cloche-common
Requires:       cloche-wallpapers-1
Requires:       cloche-look-and-feel
Requires:       redhat-text-fonts
Requires:       redhat-mono-fonts

%description
System-wide KDE Plasma settings and Konsole configuration for Cloche.
Also sets every new monitor at login to full RGB range and to an ICC profile,
made from its EDID, that gives colours like the Steam Deck's (gamescope).

%prep
%setup -q

%install
install -Dm644 etc/skel/.config/kactivitymanagerdrc       %{buildroot}/etc/skel/.config/kactivitymanagerdrc
install -Dm644 etc/skel/.config/kdeglobals                %{buildroot}/etc/skel/.config/kdeglobals
install -Dm644 etc/skel/.config/kglobalshortcutsrc        %{buildroot}/etc/skel/.config/kglobalshortcutsrc
install -Dm644 etc/skel/.config/konsolerc                 %{buildroot}/etc/skel/.config/konsolerc
install -Dm644 etc/skel/.config/kscreenlockerrc           %{buildroot}/etc/skel/.config/kscreenlockerrc
install -Dm644 etc/skel/.config/kwinrc                    %{buildroot}/etc/skel/.config/kwinrc
install -Dm644 etc/skel/.config/plasma-org.kde.plasma.desktop-appletsrc \
    %{buildroot}/etc/skel/.config/plasma-org.kde.plasma.desktop-appletsrc
install -Dm644 etc/skel/.local/share/konsole/Main.profile \
    %{buildroot}/etc/skel/.local/share/konsole/Main.profile
install -Dm644 etc/skel/.local/share/konsole/WhiteOnBlack.colorscheme \
    %{buildroot}/etc/skel/.local/share/konsole/WhiteOnBlack.colorscheme
install -Dm644 etc/xdg/kdeglobals                          %{buildroot}/etc/xdg/kdeglobals
install -Dm644 etc/xdg/kscreenlockerrc                     %{buildroot}/etc/xdg/kscreenlockerrc
install -Dm644 etc/xdg/autostart/cloche-display-defaults.desktop \
    %{buildroot}/etc/xdg/autostart/cloche-display-defaults.desktop
install -Dm755 usr/libexec/cloche-display-defaults         %{buildroot}%{_libexecdir}/cloche-display-defaults
install -Dm755 usr/libexec/cloche-vibrant-icc              %{buildroot}%{_libexecdir}/cloche-vibrant-icc
install -Dm644 usr/share/plasma/plasma-welcome/intro-customization.desktop \
    %{buildroot}%{_datadir}/plasma/plasma-welcome/intro-customization.desktop

%files
%dir /etc/skel/.config
/etc/skel/.config/kactivitymanagerdrc
/etc/skel/.config/kdeglobals
/etc/skel/.config/kglobalshortcutsrc
/etc/skel/.config/konsolerc
/etc/skel/.config/kscreenlockerrc
/etc/skel/.config/kwinrc
/etc/skel/.config/plasma-org.kde.plasma.desktop-appletsrc
%dir /etc/skel/.local/share/konsole
/etc/skel/.local/share/konsole/Main.profile
/etc/skel/.local/share/konsole/WhiteOnBlack.colorscheme
%dir /etc/xdg
/etc/xdg/kdeglobals
/etc/xdg/kscreenlockerrc
/etc/xdg/autostart/cloche-display-defaults.desktop
%{_libexecdir}/cloche-display-defaults
%{_libexecdir}/cloche-vibrant-icc
%{_datadir}/plasma/plasma-welcome/intro-customization.desktop
