Name:       mapplauncherd-booster-silica-qt5
Summary:    Application launch booster for Silica on QtQuick2
Version:    0.5.4
Release:    1
License:    LGPLv2
URL:        https://github.com/sailfishos/mapplauncherd-booster-silica
Source0:    %{name}-%{version}.tar.bz2
BuildRequires:  pkgconfig(Qt5Core)
BuildRequires:  pkgconfig(Qt5Qml)
BuildRequires:  pkgconfig(Qt5Gui)
BuildRequires:  pkgconfig(Qt5Quick)
BuildRequires:  pkgconfig(Qt5Concurrent)
BuildRequires:  pkgconfig(applauncherd) >= 4.2.3
BuildRequires:  pkgconfig(qdeclarative5-boostable)
BuildRequires:  pkgconfig(Qt5Feedback)
BuildRequires:  pkgconfig(Qt5DBus)
BuildRequires:  pkgconfig(Qt5Sql)
BuildRequires:  pkgconfig(Qt5WaylandClient)
BuildRequires:  pkgconfig(libshadowutils)
BuildRequires:  pkgconfig(mlite5)
BuildRequires:  pkgconfig(ngf-qt5)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gmodule-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(timed-qt5)
BuildRequires:  pkgconfig(systemd)
Requires(pre):  sailfish-setup
Requires(post): /usr/sbin/setcap
Requires:  sailfishsilica-qt5 >= 0.11.55
Requires:  mapplauncherd >= 4.2.3
Requires:  systemd-user-session-targets

%description
Application launch booster for Silica applications on QtQuick2.

%package media
Summary:   Application launch booster for Silica/QtQuick2 with QtMultimedia
BuildRequires:  pkgconfig(Qt5Multimedia)
Requires(pre):  sailfish-setup
Requires(post): /usr/sbin/setcap
Requires:  %{name} = %{version}-%{release}
Requires: qt5-qtdeclarative-import-multimedia
Requires: qt5-qtmultimedia-plugin-mediaservice-gstcamerabin >= 5.1.0+git25
Requires: qt5-qtmultimedia-plugin-mediaservice-gstmediaplayer
Requires:  nemo-qml-plugin-thumbnailer-qt5-video
Requires:  nemo-qml-plugin-thumbnailer-qt5
Requires:  nemo-qml-plugin-dbus-qt5
Requires:  nemo-qml-plugin-policy-qt5
Requires:  nemo-qml-plugin-time-qt5
Requires:  nemo-qml-plugin-configuration-qt5
Requires:  sailfish-components-gallery-qt5 >= 0.0.48

%description media
Application launch booster for Silica/QtQuick2 with QtMultimedia.

%package identity
Summary:   Launch identity support for Silica boosters
BuildArch: noarch
Requires:  %{name}-media = %{version}-%{release}
Requires:  %{_libexecdir}/mapplauncherd/booster-identity-client

%description identity
Use mapplauncherd's launch identity supervisor for the shared and
per-application Silica boosters.

%prep
%autosetup -n %{name}-%{version}

%build
# We intentionally disable LD_AS_NEEDED in order to be able to link to libraries that we do not use symbols from.
unset LD_AS_NEEDED
%qmake5

%make_build

%install
%qmake_install

mkdir -p %{buildroot}%{_userunitdir}/user-session.target.wants || true
ln -s ../booster-silica-qt5.service %{buildroot}%{_userunitdir}/user-session.target.wants/
ln -s ../booster-silica-media.service %{buildroot}%{_userunitdir}/user-session.target.wants/

for unit in booster-silica-qt5 booster-silica-qt5@ booster-silica-media booster-silica-media@; do
    install -D -m 0644 identity/$unit.conf %{buildroot}%{_userunitdir}/$unit.service.d/50-booster-identity.conf
done

%files identity
%dir %{_userunitdir}/booster-silica-qt5.service.d
%dir %{_userunitdir}/booster-silica-qt5@.service.d
%dir %{_userunitdir}/booster-silica-media.service.d
%dir %{_userunitdir}/booster-silica-media@.service.d
%{_userunitdir}/booster-silica-qt5.service.d/50-booster-identity.conf
%{_userunitdir}/booster-silica-qt5@.service.d/50-booster-identity.conf
%{_userunitdir}/booster-silica-media.service.d/50-booster-identity.conf
%{_userunitdir}/booster-silica-media@.service.d/50-booster-identity.conf

%files media
%attr(2755, root, privileged) %{_libexecdir}/mapplauncherd/booster-silica-media
%{_datadir}/booster-silica-media
%{_userunitdir}/booster-silica-media.service
%{_userunitdir}/booster-silica-media@.service
%{_userunitdir}/user-session.target.wants/booster-silica-media.service

%files
%license COPYING.LESSER
%attr(2755, root, privileged) %{_libexecdir}/mapplauncherd/booster-silica-qt5
%attr(2755, root, privileged) %{_libexecdir}/mapplauncherd/booster-silica-session
%{_datadir}/booster-silica-qt5
%{_userunitdir}/booster-silica-qt5.service
%{_userunitdir}/booster-silica-qt5@.service
%{_userunitdir}/user-session.target.wants/booster-silica-qt5.service
