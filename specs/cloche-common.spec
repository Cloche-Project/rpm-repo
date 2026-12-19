Name:           cloche-common
Version:        45.0
Release:        %{?build_timestamp}%{!?build_timestamp:1}%{?dist}
Summary:        Core identity and configuration for Cloche
License:        Apache-2.0
URL:            https://github.com/cloche-project/cloche-standard
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Requires:       fastfetch
Requires:       distrobox

%description
Base configuration and branding for Cloche, independent of desktop environment.

%prep
%setup -q

%install
install -Dm644 usr/share/icons/breeze/places/cloche-symbolic-current.svg \
    %{buildroot}/usr/share/icons/breeze/places/cloche-symbolic-current.svg
install -Dm644 etc/fastfetch/config.jsonc \
    %{buildroot}/etc/fastfetch/config.jsonc
install -Dm755 etc/profile.d/cloche-fetch.sh \
    %{buildroot}/etc/profile.d/cloche-fetch.sh
install -Dm755 etc/profile.d/cloche-welcome.sh \
    %{buildroot}/etc/profile.d/cloche-welcome.sh
install -Dm644 usr/share/cloche/logo.txt \
    %{buildroot}/usr/share/cloche/logo.txt
# Firefox policy: Firefox's own home page, no distro bookmarks/start page/welcome page. The Fedora
# and CentOS builds point these at start.fedoraproject.org, centos.org or a missing local file.
install -Dm644 etc/firefox/policies/policies.json \
    %{buildroot}/etc/firefox/policies/policies.json

%post
# 
if [ ! -f /etc/distrobox/distrobox.ini ]; then
    mkdir -p /etc/distrobox
    cp /dev/stdin /etc/distrobox/distrobox.ini << 'EOF'
EOF
fi

%files
/usr/share/icons/breeze/places/cloche-symbolic-current.svg
/etc/fastfetch/config.jsonc
/etc/profile.d/cloche-fetch.sh
/etc/profile.d/cloche-welcome.sh
/usr/share/cloche/logo.txt
%dir /etc/firefox
%dir /etc/firefox/policies
%config(noreplace) /etc/firefox/policies/policies.json