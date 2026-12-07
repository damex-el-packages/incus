%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/incus/commits/production
%define debug_package %{nil}

Name: damex-incus-release
Version: 0.2.0
Release: 1%{?dist}
Summary: damex incus repository configuration
License: MIT
URL: https://yum-repositories.damex.org
BuildArch: noarch

%description
This package contains the damex-incus repository configuration.

%prep

%build

%install
%{__install} -d %{buildroot}%{_sysconfdir}/yum.repos.d
%{__cat} <<'EOF' > %{buildroot}%{_sysconfdir}/yum.repos.d/damex-incus.repo
[damex-incus]
name = damex-incus
baseurl = https://yum-repositories.damex.org/incus/el/$releasever/$basearch
gpgcheck = 1
repo_gpgcheck = 1
gpgkey = https://yum-repositories.damex.org/incus/incus-2036-09-25.asc
EOF

%files
%config %{_sysconfdir}/yum.repos.d/damex-incus.repo

%changelog
%autochangelog
