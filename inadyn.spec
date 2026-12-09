%define debug_package %{nil}

Summary:	A client to update host entries on DynDNS-like services
Name:		inadyn
Version:	2.13.0
Release:	1
License:	GPLv2+
Group:		System/Configuration/Networking
URL:		https://github.com/troglobit/inadyn
Source0:	https://github.com/troglobit/inadyn/releases/download/v%{version}/inadyn-%{version}.tar.gz

BuildSystem:	autotools
BuildRequires:	make
BuildRequires:	pkgconfig(libconfuse)
BuildRequires:	pkgconfig(gnutls)
BuildRequires:	pkgconfig(nettle)
BuildRequires:	pkgconfig(systemd)

%description
INADYN is a dynamic DNS client. It keeps the address published for a
hostname in sync with the machine it runs on.

2.13.0 is the last In-a-Dyn release. The configuration file is the v2
libconfuse format and is not compatible with the 1.x inadyn.conf.
HTTPS uses GnuTLS. New providers include Porkbun and domene.shop, and
Cloudflare round-robin records.

%prep -a
# Nettle 4 dropped nettle/sha.h and the length argument of the digest calls.
sed -i 's|<nettle/sha.h>|<nettle/sha1.h>|' src/gnutls_hash.c
sed -i -e 's|md5_digest(&ctx, MD5_DIGEST_SIZE, output)|md5_digest(\&ctx, output)|' \
	-e 's|sha1_digest(&ctx, SHA1_DIGEST_SIZE, output)|sha1_digest(\&ctx, output)|' \
	src/gnutls_hash.c

%install -a
install -D -m 600 examples/inadyn.conf %{buildroot}%{_sysconfdir}/inadyn.conf

%files
%doc README.md COPYING ChangeLog.md
%{_defaultdocdir}/%{name}/examples
%{_sbindir}/inadyn
%{_unitdir}/inadyn.service
%attr(600,root,root) %config(noreplace) %{_sysconfdir}/inadyn.conf
%{_mandir}/man5/inadyn.conf.5*
%{_mandir}/man8/inadyn.8*
