# 18068: Optional dependency tests not fully running

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18068](https://github.com/sympy/sympy/issues/18068) |
| **State** | open |
| **Labels** | `Testing`, `Travis`, `printing.tensorflow` |
| **Opened** | 2019-12-18 |
| **Updated** | 2019-12-19 |

## Body

I reran this job from #18062 because it failed due to a sporadic tensorflow error:
https://travis-ci.org/sympy/sympy/jobs/626612518?utm_medium=notification&utm_source=github_status

It now says it has completed in 2 minutes but it should take about 20 minutes. The log is below.

So there are two problems here:

1. The intermittent tensorflow failure which crops up regularly.
2. Somehow the optional dependency test job can trick itself into thinking the tests have passed without running them all

<details><summary>CLICK FOR LOG</summary>
<p>

```

travis_fold:start:worker_info
[0K[33;1mWorker information[0m
hostname: c4a7aa67-2f29-420f-9936-0e92eb1279d5@1.worker-org-78789cc49c-shvmz.gce-production-3
version: v6.2.6 https://github.com/travis-ci/worker/tree/ba21bd30589fd152126e13df30e0cc78ccdf2837
instance: travis-job-e1cc2e6b-4797-4f71-a1de-9fbc4624f9e8 travis-ci-garnet-trusty-1512502259-986baf0 (via amqp)
startup: 6.37636628s
travis_fold:end:worker_info
[0Ktravis_time:start:02b9f873
[0Ktravis_time:end:02b9f873:start=1576667819642551811,finish=1576667819788715452,duration=146163641,event=no_world_writable_dirs
[0Ktravis_time:start:28019964
[0Ktravis_time:end:28019964:start=1576667819791596945,finish=1576667819798328743,duration=6731798,event=agent
[0Ktravis_time:start:295641a8
[0Ktravis_time:end:295641a8:start=1576667819800720441,finish=1576667819802526192,duration=1805751,event=check_unsupported
[0Ktravis_time:start:1353f502
[0Ktravis_fold:start:system_info
[0K[33;1mBuild system information[0m
Build language: python
Build group: stable
Build dist: trusty
Build id: 626612499
Job id: 626612518
Runtime kernel version: 4.4.0-101-generic
travis-build version: 2dca56efb
[34m[1mBuild image provisioning date and time[0m
Tue Dec  5 19:58:13 UTC 2017
[34m[1mOperating System Details[0m
Distributor ID:	Ubuntu
Description:	Ubuntu 14.04.5 LTS
Release:	14.04
Codename:	trusty
[34m[1mCookbooks Version[0m
7c2c6a6 https://github.com/travis-ci/travis-cookbooks/tree/7c2c6a6
[34m[1mgit version[0m
git version 2.15.1
[34m[1mbash version[0m
GNU bash, version 4.3.11(1)-release (x86_64-pc-linux-gnu)
[34m[1mgcc version[0m
gcc (Ubuntu 4.8.4-2ubuntu1~14.04.3) 4.8.4
Copyright (C) 2013 Free Software Foundation, Inc.
This is free software; see the source for copying conditions.  There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

[34m[1mdocker version[0m
Client:
 Version:      17.09.0-ce
 API version:  1.32
 Go version:   go1.8.3
 Git commit:   afdb6d4
 Built:        Tue Sep 26 22:42:38 2017
 OS/Arch:      linux/amd64

Server:
 Version:      17.09.0-ce
 API version:  1.32 (minimum version 1.12)
 Go version:   go1.8.3
 Git commit:   afdb6d4
 Built:        Tue Sep 26 22:41:20 2017
 OS/Arch:      linux/amd64
 Experimental: false
[34m[1mclang version[0m
clang version 5.0.0 (tags/RELEASE_500/final)
Target: x86_64-unknown-linux-gnu
Thread model: posix
InstalledDir: /usr/local/clang-5.0.0/bin
[34m[1mjq version[0m
jq-1.5
[34m[1mbats version[0m
Bats 0.4.0
[34m[1mshellcheck version[0m
0.4.6
[34m[1mshfmt version[0m
v2.0.0
[34m[1mccache version[0m
ccache version 3.1.9

Copyright (C) 2002-2007 Andrew Tridgell
Copyright (C) 2009-2011 Joel Rosdahl

This program is free software; you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation; either version 3 of the License, or (at your option) any later
version.
[34m[1mcmake version[0m
cmake version 3.9.2

CMake suite maintained and supported by Kitware (kitware.com/cmake).
[34m[1mheroku version[0m
heroku-cli/6.14.39-addc925 (linux-x64) node-v9.2.0
[34m[1mimagemagick version[0m
Version: ImageMagick 6.7.7-10 2017-07-31 Q16 http://www.imagemagick.org
[34m[1mmd5deep version[0m
4.2
[34m[1mmercurial version[0m
Mercurial Distributed SCM (version 4.2.2)
(see https://mercurial-scm.org for more information)

Copyright (C) 2005-2017 Matt Mackall and others
This is free software; see the source for copying conditions. There is NO
warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
[34m[1mmysql version[0m
mysql  Ver 14.14 Distrib 5.6.33, for debian-linux-gnu (x86_64) using  EditLine wrapper
[34m[1mopenssl version[0m
OpenSSL 1.0.1f 6 Jan 2014
[34m[1mpacker version[0m
Packer v1.0.2

Your version of Packer is out of date! The latest version
is 1.1.2. You can update by downloading from www.packer.io
[34m[1mpostgresql client version[0m
psql (PostgreSQL) 9.6.6
[34m[1mragel version[0m
Ragel State Machine Compiler version 6.8 Feb 2013
Copyright (c) 2001-2009 by Adrian Thurston
[34m[1msubversion version[0m
svn, version 1.8.8 (r1568071)
   compiled Aug 10 2017, 17:20:39 on x86_64-pc-linux-gnu

Copyright (C) 2013 The Apache Software Foundation.
This software consists of contributions made by many people;
see the NOTICE file for more information.
Subversion is open source software, see http://subversion.apache.org/

The following repository access (RA) modules are available:

* ra_svn : Module for accessing a repository using the svn network protocol.
  - with Cyrus SASL authentication
  - handles 'svn' scheme
* ra_local : Module for accessing a repository on local disk.
  - handles 'file' scheme
* ra_serf : Module for accessing a repository via WebDAV protocol using serf.
  - using serf 1.3.3
  - handles 'http' scheme
  - handles 'https' scheme

[34m[1msudo version[0m
Sudo version 1.8.9p5
Configure options: --prefix=/usr -v --with-all-insults --with-pam --with-fqdn --with-logging=syslog --with-logfac=authpriv --with-env-editor --with-editor=/usr/bin/editor --with-timeout=15 --with-password-timeout=0 --with-passprompt=[sudo] password for %p:  --without-lecture --with-tty-tickets --disable-root-mailer --enable-admin-flag --with-sendmail=/usr/sbin/sendmail --with-timedir=/var/lib/sudo --mandir=/usr/share/man --libexecdir=/usr/lib/sudo --with-sssd --with-sssd-lib=/usr/lib/x86_64-linux-gnu --with-selinux
Sudoers policy plugin version 1.8.9p5
Sudoers file grammar version 43

Sudoers path: /etc/sudoers
Authentication methods: 'pam'
Syslog facility if syslog is being used for logging: authpriv
Syslog priority to use when user authenticates successfully: notice
Syslog priority to use when user authenticates unsuccessfully: alert
Send mail if the user is not in sudoers
Use a separate timestamp for each user/tty combo
Lecture user the first time they run sudo
Root may run sudo
Allow some information gathering to give useful error messages
Require fully-qualified hostnames in the sudoers file
Visudo will honor the EDITOR environment variable
Set the LOGNAME and USER environment variables
Length at which to wrap log file lines (0 for no wrap): 80
Authentication timestamp timeout: 15.0 minutes
Password prompt timeout: 0.0 minutes
Number of tries to enter a password: 3
Umask to use or 0777 to use user's: 022
Path to mail program: /usr/sbin/sendmail
Flags for mail program: -t
Address to send mail to: root
Subject line for mail messages: *** SECURITY information for %h ***
Incorrect password message: Sorry, try again.
Path to authentication timestamp dir: /var/lib/sudo
Default password prompt: [sudo] password for %p: 
Default user to run commands as: root
Value to override user's $PATH with: /usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin
Path to the editor for use by visudo: /usr/bin/editor
When to require a password for 'list' pseudocommand: any
When to require a password for 'verify' pseudocommand: all
File descriptors >= 3 will be closed before executing a command
Environment variables to check for sanity:
	TZ
	TERM
	LINGUAS
	LC_*
	LANGUAGE
	LANG
	COLORTERM
Environment variables to remove:
	RUBYOPT
	RUBYLIB
	PYTHONUSERBASE
	PYTHONINSPECT
	PYTHONPATH
	PYTHONHOME
	TMPPREFIX
	ZDOTDIR
	READNULLCMD
	NULLCMD
	FPATH
	PERL5DB
	PERL5OPT
	PERL5LIB
	PERLLIB
	PERLIO_DEBUG 
	JAVA_TOOL_OPTIONS
	SHELLOPTS
	GLOBIGNORE
	PS4
	BASH_ENV
	ENV
	TERMCAP
	TERMPATH
	TERMINFO_DIRS
	TERMINFO
	_RLD*
	LD_*
	PATH_LOCALE
	NLSPATH
	HOSTALIASES
	RES_OPTIONS
	LOCALDOMAIN
	CDPATH
	IFS
Environment variables to preserve:
	JAVA_HOME
	TRAVIS
	CI
	DEBIAN_FRONTEND
	XAUTHORIZATION
	XAUTHORITY
	PS2
	PS1
	PATH
	LS_COLORS
	KRB5CCNAME
	HOSTNAME
	HOME
	DISPLAY
	COLORS
Locale to use while parsing sudoers: C
Directory in which to store input/output logs: /var/log/sudo-io
File in which to store the input/output log: %{seq}
Add an entry to the utmp/utmpx file when allocating a pty
PAM service name to use
PAM service name to use for login shells
Create a new PAM session for the command to run in
Maximum I/O log sequence number: 0

Local IP address and netmask pairs:
	10.240.0.28/255.255.255.255
	172.17.0.1/255.255.0.0

Sudoers I/O plugin version 1.8.9p5
[34m[1mgzip version[0m
gzip 1.6
Copyright (C) 2007, 2010, 2011 Free Software Foundation, Inc.
Copyright (C) 1993 Jean-loup Gailly.
This is free software.  You may redistribute copies of it under the terms of
the GNU General Public License <http://www.gnu.org/licenses/gpl.html>.
There is NO WARRANTY, to the extent permitted by law.

Written by Jean-loup Gailly.
[34m[1mzip version[0m
Copyright (c) 1990-2008 Info-ZIP - Type 'zip "-L"' for software license.
This is Zip 3.0 (July 5th 2008), by Info-ZIP.
Currently maintained by E. Gordon.  Please send bug reports to
the authors using the web page at www.info-zip.org; see README for details.

Latest sources and executables are at ftp://ftp.info-zip.org/pub/infozip,
as of above date; see http://www.info-zip.org/ for other sites.

Compiled with gcc 4.8.2 for Unix (Linux ELF) on Oct 21 2013.

Zip special compilation options:
	USE_EF_UT_TIME       (store Universal Time)
	BZIP2_SUPPORT        (bzip2 library version 1.0.6, 6-Sept-2010)
	    bzip2 code and library copyright (c) Julian R Seward
	    (See the bzip2 license for terms of use)
	SYMLINK_SUPPORT      (symbolic links supported)
	LARGE_FILE_SUPPORT   (can read and write large files on file system)
	ZIP64_SUPPORT        (use Zip64 to store large files in archives)
	UNICODE_SUPPORT      (store and read UTF-8 Unicode paths)
	STORE_UNIX_UIDs_GIDs (store UID/GID sizes/values using new extra field)
	UIDGID_NOT_16BIT     (old Unix 16-bit UID/GID extra field not used)
	[encryption, version 2.91 of 05 Jan 2007] (modified for Zip 3)

Encryption notice:
	The encryption code of this program is not copyrighted and is
	put in the public domain.  It was originally written in Europe
	and, to the best of our knowledge, can be freely distributed
	in both source and object forms from any country, including
	the USA under License Exception TSU of the U.S. Export
	Administration Regulations (section 740.13(e)) of 6 June 2002.

Zip environment options:
             ZIP:  [none]
          ZIPOPT:  [none]
[34m[1mvim version[0m
VIM - Vi IMproved 7.4 (2013 Aug 10, compiled Nov 24 2016 16:43:18)
Included patches: 1-52
Extra patches: 8.0.0056
Modified by pkg-vim-maintainers@lists.alioth.debian.org
Compiled by buildd@
Huge version without GUI.  Features included (+) or not (-):
+acl             +farsi           +mouse_netterm   +syntax
+arabic          +file_in_path    +mouse_sgr       +tag_binary
+autocmd         +find_in_path    -mouse_sysmouse  +tag_old_static
-balloon_eval    +float           +mouse_urxvt     -tag_any_white
-browse          +folding         +mouse_xterm     -tcl
++builtin_terms  -footer          +multi_byte      +terminfo
+byte_offset     +fork()          +multi_lang      +termresponse
+cindent         +gettext         -mzscheme        +textobjects
-clientserver    -hangul_input    +netbeans_intg   +title
-clipboard       +iconv           +path_extra      -toolbar
+cmdline_compl   +insert_expand   -perl            +user_commands
+cmdline_hist    +jumplist        +persistent_undo +vertsplit
+cmdline_info    +keymap          +postscript      +virtualedit
+comments        +langmap         +printer         +visual
+conceal         +libcall         +profile         +visualextra
+cryptv          +linebreak       +python          +viminfo
+cscope          +lispindent      -python3         +vreplace
+cursorbind      +listcmds        +quickfix        +wildignore
+cursorshape     +localmap        +reltime         +wildmenu
+dialog_con      -lua             +rightleft       +windows
+diff            +menu            -ruby            +writebackup
+digraphs        +mksession       +scrollbind      -X11
-dnd             +modify_fname    +signs           -xfontset
-ebcdic          +mouse           +smartindent     -xim
+emacs_tags      -mouseshape      -sniff           -xsmp
+eval            +mouse_dec       +startuptime     -xterm_clipboard
+ex_extra        +mouse_gpm       +statusline      -xterm_save
+extra_search    -mouse_jsbterm   -sun_workshop    -xpm
   system vimrc file: "$VIM/vimrc"
     user vimrc file: "$HOME/.vimrc"
 2nd user vimrc file: "~/.vim/vimrc"
      user exrc file: "$HOME/.exrc"
  fall-back for $VIM: "/usr/share/vim"
Compilation: gcc -c -I. -Iproto -DHAVE_CONFIG_H     -g -O2 -fstack-protector --param=ssp-buffer-size=4 -Wformat -Werror=format-security -U_FORTIFY_SOURCE -D_FORTIFY_SOURCE=1      
Linking: gcc   -Wl,-Bsymbolic-functions -Wl,-z,relro -Wl,--as-needed -o vim        -lm -ltinfo -lnsl  -lselinux  -lacl -lattr -lgpm -ldl    -L/usr/lib/python2.7/config-x86_64-linux-gnu -lpython2.7 -lpthread -ldl -lutil -lm -Xlinker -export-dynamic -Wl,-O1 -Wl,-Bsymbolic-functions      
[34m[1miptables version[0m
iptables v1.4.21
[34m[1mcurl version[0m
curl 7.35.0 (x86_64-pc-linux-gnu) libcurl/7.35.0 OpenSSL/1.0.1f zlib/1.2.8 libidn/1.28 librtmp/2.3
[34m[1mwget version[0m
GNU Wget 1.15 built on linux-gnu.
[34m[1mrsync version[0m
rsync  version 3.1.0  protocol version 31
[34m[1mgimme version[0m
v1.2.0
[34m[1mnvm version[0m
0.33.6
[34m[1mperlbrew version[0m
/home/travis/perl5/perlbrew/bin/perlbrew  - App::perlbrew/0.80
[34m[1mphpenv version[0m
rbenv 1.1.1-25-g6aa70b6
[34m[1mrvm version[0m
rvm 1.29.3 (latest) by Michal Papis, Piotr Kuczynski, Wayne E. Seguin [https://rvm.io]
[34m[1mdefault ruby version[0m
ruby 2.4.1p111 (2017-03-22 revision 58053) [x86_64-linux]
[34m[1mCouchDB version[0m
couchdb 1.6.1
[34m[1mElasticSearch version[0m
5.5.0
[34m[1mInstalled Firefox version[0m
firefox 56.0.2
[34m[1mMongoDB version[0m
MongoDB 3.4.10
[34m[1mPhantomJS version[0m
2.1.1
[34m[1mPre-installed PostgreSQL versions[0m
9.2.24
9.3.20
9.4.15
9.5.10
9.6.6
[34m[1mRabbitMQ Version[0m
3.6.14
[34m[1mRedis version[0m
redis-server 4.0.6
[34m[1mriak version[0m
2.2.3
[34m[1mPre-installed Go versions[0m
1.7.4
[34m[1mant version[0m
Apache Ant(TM) version 1.9.3 compiled on April 8 2014
[34m[1mmvn version[0m
Apache Maven 3.5.2 (138edd61fd100ec658bfa2d307c43b76940a5d7d; 2017-10-18T07:58:13Z)
Maven home: /usr/local/maven-3.5.2
Java version: 1.8.0_151, vendor: Oracle Corporation
Java home: /usr/lib/jvm/java-8-oracle/jre
Default locale: en_US, platform encoding: UTF-8
OS name: "linux", version: "4.4.0-98-generic", arch: "amd64", family: "unix"
[34m[1mgradle version[0m

------------------------------------------------------------
Gradle 4.0.1
------------------------------------------------------------

Build time:   2017-07-07 14:02:41 UTC
Revision:     38e5dc0f772daecca1d2681885d3d85414eb6826

Groovy:       2.4.11
Ant:          Apache Ant(TM) version 1.9.6 compiled on June 29 2015
JVM:          1.8.0_151 (Oracle Corporation 25.151-b12)
OS:           Linux 4.4.0-98-generic amd64

[34m[1mlein version[0m
Leiningen 2.8.1 on Java 1.8.0_151 Java HotSpot(TM) 64-Bit Server VM
[34m[1mPre-installed Node.js versions[0m
v4.8.6
v6.12.0
v6.12.1
v8.9
v8.9.1
[34m[1mphpenv versions[0m
  system
  5.6
* 5.6.32 (set by /home/travis/.phpenv/version)
  7.0
  7.0.25
  7.1
  7.1.11
  hhvm
  hhvm-stable
[34m[1mcomposer --version[0m
Composer version 1.5.2 2017-09-11 16:59:25
[34m[1mPre-installed Ruby versions[0m
ruby-2.2.7
ruby-2.3.4
ruby-2.4.1
travis_fold:end:system_info
[0K
travis_time:end:1353f502:start=1576667819805108355,finish=1576667819810466386,duration=5358031,event=show_system_info
[0Ktravis_time:start:12569ca0
[0Ktravis_time:end:12569ca0:start=1576667819812927127,finish=1576667819832049197,duration=19122070,event=rm_riak_source
[0Ktravis_time:start:087a94ee
[0Ktravis_time:end:087a94ee:start=1576667819834857244,finish=1576667819840190495,duration=5333251,event=fix_rwky_redis
[0Ktravis_time:start:1c94d180
[0Ktravis_time:end:1c94d180:start=1576667819843042824,finish=1576667820278298867,duration=435256043,event=wait_for_network
[0Ktravis_time:start:23153e5c
[0Ktravis_time:end:23153e5c:start=1576667820280973333,finish=1576667821735515942,duration=1454542609,event=update_apt_keys
[0Ktravis_time:start:0e8b327c
[0Ktravis_time:end:0e8b327c:start=1576667821738183862,finish=1576667822616892743,duration=878708881,event=fix_hhvm_source
[0Ktravis_time:start:10f118dc
[0Ktravis_time:end:10f118dc:start=1576667822619700885,finish=1576667822627454659,duration=7753774,event=update_mongo_arch
[0Ktravis_time:start:150163e0
[0Ktravis_time:end:150163e0:start=1576667822629887323,finish=1576667822661838038,duration=31950715,event=fix_sudo_enabled_trusty
[0Ktravis_time:start:06011816
[0Ktravis_time:end:06011816:start=1576667822664553366,finish=1576667822666387937,duration=1834571,event=update_glibc
[0Ktravis_time:start:075569fd
[0Ktravis_time:end:075569fd:start=1576667822668929381,finish=1576667822675422046,duration=6492665,event=clean_up_path
[0Ktravis_time:start:2b4a774e
[0Ktravis_time:end:2b4a774e:start=1576667822677799723,finish=1576667822684144574,duration=6344851,event=fix_resolv_conf
[0Ktravis_time:start:020082f2
[0Ktravis_time:end:020082f2:start=1576667822686587717,finish=1576667822693478399,duration=6890682,event=fix_etc_hosts
[0Ktravis_time:start:094c3309
[0Ktravis_time:end:094c3309:start=1576667822695889364,finish=1576667822702454806,duration=6565442,event=fix_mvn_settings_xml
[0Ktravis_time:start:00c00567
[0Ktravis_time:end:00c00567:start=1576667822704933278,finish=1576667822712068173,duration=7134895,event=no_ipv6_localhost
[0Ktravis_time:start:1a051f94
[0Ktravis_time:end:1a051f94:start=1576667822714489614,finish=1576667822716303642,duration=1814028,event=fix_etc_mavenrc
[0Ktravis_time:start:0b841a70
[0Ktravis_time:end:0b841a70:start=1576667822718710442,finish=1576667822721137303,duration=2426861,event=fix_wwdr_certificate
[0Ktravis_time:start:24189cc0
[0Ktravis_time:end:24189cc0:start=1576667822723814229,finish=1576667822742164910,duration=18350681,event=put_localhost_first
[0Ktravis_time:start:1acceb00
[0Ktravis_time:end:1acceb00:start=1576667822744931516,finish=1576667822747516393,duration=2584877,event=home_paths
[0Ktravis_time:start:0aedf926
[0Ktravis_time:end:0aedf926:start=1576667822749906403,finish=1576667822760161345,duration=10254942,event=disable_initramfs
[0Ktravis_time:start:089b333a
[0Ktravis_time:end:089b333a:start=1576667822762545971,finish=1576667823001811212,duration=239265241,event=disable_ssh_roaming
[0Ktravis_time:start:17bf3274
[0Ktravis_time:end:17bf3274:start=1576667823004526990,finish=1576667823006485789,duration=1958799,event=debug_tools
[0Ktravis_time:start:007ba548
[0Ktravis_time:end:007ba548:start=1576667823008982873,finish=1576667823011648223,duration=2665350,event=uninstall_oclint
[0Ktravis_time:start:0e18f7ed
[0Ktravis_time:end:0e18f7ed:start=1576667823014109837,finish=1576667823016806599,duration=2696762,event=rvm_use
[0Ktravis_time:start:0475a76d
[0Ktravis_time:end:0475a76d:start=1576667823019288784,finish=1576667823025394124,duration=6105340,event=rm_etc_boto_cfg
[0Ktravis_time:start:0598a11b
[0Ktravis_time:end:0598a11b:start=1576667823027791789,finish=1576667823029577631,duration=1785842,event=rm_oraclejdk8_symlink
[0Ktravis_time:start:1b70f7c0
[0Ktravis_time:end:1b70f7c0:start=1576667823032078849,finish=1576667823074269718,duration=42190869,event=enable_i386
[0Ktravis_time:start:1034afd8
[0Ktravis_time:end:1034afd8:start=1576667823076762291,finish=1576667823080382926,duration=3620635,event=update_rubygems
[0Ktravis_time:start:099de540
[0Ktravis_time:end:099de540:start=1576667823082828646,finish=1576667823890636015,duration=807807369,event=ensure_path_components
[0Ktravis_time:start:0e7a16c4
[0Ktravis_time:end:0e7a16c4:start=1576667823893449276,finish=1576667823895417831,duration=1968555,event=redefine_curl
[0Ktravis_time:start:19b7d661
[0Ktravis_time:end:19b7d661:start=1576667823897948206,finish=1576667823899886981,duration=1938775,event=nonblock_pipe
[0Ktravis_time:start:0eeab380
[0Ktravis_time:end:0eeab380:start=1576667823902461726,finish=1576667823935555833,duration=33094107,event=apt_get_update
[0Ktravis_time:start:044bea5c
[0Ktravis_time:end:044bea5c:start=1576667823938481772,finish=1576667823940274460,duration=1792688,event=deprecate_xcode_64
[0Ktravis_time:start:036e2050
[0Ktravis_time:end:036e2050:start=1576667823942661453,finish=1576667827609950767,duration=3667289314,event=update_heroku
[0Ktravis_time:start:02b6c1d0
[0Ktravis_time:end:02b6c1d0:start=1576667827612788995,finish=1576667827614714949,duration=1925954,event=shell_session_update
[0Ktravis_time:start:015d3f3a
[0Ktravis_fold:start:docker_mtu
[0Kdocker stop/waiting
docker start/running, process 3844
travis_fold:end:docker_mtu
[0Ktravis_time:end:015d3f3a:start=1576667827617143201,finish=1576667828808757944,duration=1191614743,event=set_docker_mtu
[0Ktravis_time:start:0b62b40f
[0Ktravis_fold:start:resolvconf
[0Kresolvconf stop/waiting
resolvconf start/running
travis_fold:end:resolvconf
[0Ktravis_time:end:0b62b40f:start=1576667828811464279,finish=1576667828861929076,duration=50464797,event=resolvconf
[0Ktravis_time:start:034aacb2
[0Ktravis_time:end:034aacb2:start=1576667828864389337,finish=1576667828940125157,duration=75735820,event=maven_central_mirror
[0Ktravis_time:start:00bba070
[0Ktravis_time:end:00bba070:start=1576667828944754385,finish=1576667828946631266,duration=1876881,event=fix_ps4
[0Ktravis_time:start:0eb01937
[0K
travis_fold:start:git.checkout
[0Ktravis_time:start:06e8b5be
[0K$ git clone --depth=50 https://github.com/sympy/sympy.git sympy/sympy
Cloning into 'sympy/sympy'...
remote: Enumerating objects: 104201, done.[K
remote: Counting objects:   0% (1/104201)[K
remote: Counting objects:   1% (1043/104201)[K
remote: Counting objects:   2% (2085/104201)[K
remote: Counting objects:   3% (3127/104201)[K
remote: Counting objects:   4% (4169/104201)[K
remote: Counting objects:   5% (5211/104201)[K
remote: Counting objects:   6% (6253/104201)[K
remote: Counting objects:   7% (7295/104201)[K
remote: Counting objects:   8% (8337/104201)[K
remote: Counting objects:   9% (9379/104201)[K
remote: Counting objects:  10% (10421/104201)[K
remote: Counting objects:  11% (11463/104201)[K
remote: Counting objects:  12% (12505/104201)[K
remote: Counting objects:  13% (13547/104201)[K
remote: Counting objects:  14% (14589/104201)[K
remote: Counting objects:  15% (15631/104201)[K
remote: Counting objects:  16% (16673/104201)[K
remote: Counting objects:  17% (17715/104201)[K
remote: Counting objects:  18% (18757/104201)[K
remote: Counting objects:  19% (19799/104201)[K
remote: Counting objects:  20% (20841/104201)[K
remote: Counting objects:  21% (21883/104201)[K
remote: Counting objects:  22% (22925/104201)[K
remote: Counting objects:  23% (23967/104201)[K
remote: Counting objects:  24% (25009/104201)[K
remote: Counting objects:  25% (26051/104201)[K
remote: Counting objects:  26% (27093/104201)[K
remote: Counting objects:  27% (28135/104201)[K
remote: Counting objects:  28% (29177/104201)[K
remote: Counting objects:  29% (30219/104201)[K
remote: Counting objects:  30% (31261/104201)[K
remote: Counting objects:  31% (32303/104201)[K
remote: Counting objects:  32% (33345/104201)[K
remote: Counting objects:  33% (34387/104201)[K
remote: Counting objects:  34% (35429/104201)[K
remote: Counting objects:  35% (36471/104201)[K
remote: Counting objects:  36% (37513/104201)[K
remote: Counting objects:  37% (38555/104201)[K
remote: Counting objects:  38% (39597/104201)[K
remote: Counting objects:  39% (40639/104201)[K
remote: Counting objects:  40% (41681/104201)[K
remote: Counting objects:  41% (42723/104201)[K
remote: Counting objects:  42% (43765/104201)[K
remote: Counting objects:  43% (44807/104201)[K
remote: Counting objects:  44% (45849/104201)[K
remote: Counting objects:  45% (46891/104201)[K
remote: Counting objects:  46% (47933/104201)[K
remote: Counting objects:  47% (48975/104201)[K
remote: Counting objects:  48% (50017/104201)[K
remote: Counting objects:  49% (51059/104201)[K
remote: Counting objects:  50% (52101/104201)[K
remote: Counting objects:  51% (53143/104201)[K
remote: Counting objects:  52% (54185/104201)[K
remote: Counting objects:  53% (55227/104201)[K
remote: Counting objects:  54% (56269/104201)[K
remote: Counting objects:  55% (57311/104201)[K
remote: Counting objects:  56% (58353/104201)[K
remote: Counting objects:  57% (59395/104201)[K
remote: Counting objects:  58% (60437/104201)[K
remote: Counting objects:  59% (61479/104201)[K
remote: Counting objects:  60% (62521/104201)[K
remote: Counting objects:  61% (63563/104201)[K
remote: Counting objects:  62% (64605/104201)[K
remote: Counting objects:  63% (65647/104201)[K
remote: Counting objects:  64% (66689/104201)[K
remote: Counting objects:  65% (67731/104201)[K
remote: Counting objects:  66% (68773/104201)[K
remote: Counting objects:  67% (69815/104201)[K
remote: Counting objects:  68% (70857/104201)[K
remote: Counting objects:  69% (71899/104201)[K
remote: Counting objects:  70% (72941/104201)[K
remote: Counting objects:  71% (73983/104201)[K
remote: Counting objects:  72% (75025/104201)[K
remote: Counting objects:  73% (76067/104201)[K
remote: Counting objects:  74% (77109/104201)[K
remote: Counting objects:  75% (78151/104201)[K
remote: Counting objects:  76% (79193/104201)[K
remote: Counting objects:  77% (80235/104201)[K
remote: Counting objects:  78% (81277/104201)[K
remote: Counting objects:  79% (82319/104201)[K
remote: Counting objects:  80% (83361/104201)[K
remote: Counting objects:  81% (84403/104201)[K
remote: Counting objects:  82% (85445/104201)[K
remote: Counting objects:  83% (86487/104201)[K
remote: Counting objects:  84% (87529/104201)[K
remote: Counting objects:  85% (88571/104201)[K
remote: Counting objects:  86% (89613/104201)[K
remote: Counting objects:  87% (90655/104201)[K
remote: Counting objects:  88% (91697/104201)[K
remote: Counting objects:  89% (92739/104201)[K
remote: Counting objects:  90% (93781/104201)[K
remote: Counting objects:  91% (94823/104201)[K
remote: Counting objects:  92% (95865/104201)[K
remote: Counting objects:  93% (96907/104201)[K
remote: Counting objects:  94% (97949/104201)[K
remote: Counting objects:  95% (98991/104201)[K
remote: Counting objects:  96% (100033/104201)[K
remote: Counting objects:  97% (101075/104201)[K
remote: Counting objects:  98% (102117/104201)[K
remote: Counting objects:  99% (103159/104201)[K
remote: Counting objects: 100% (104201/104201)[K
remote: Counting objects: 100% (104201/104201), done.[K
remote: Compressing objects:   0% (1/29153)[K
remote: Compressing objects:   1% (292/29153)[K
remote: Compressing objects:   2% (584/29153)[K
remote: Compressing objects:   3% (875/29153)[K
remote: Compressing objects:   4% (1167/29153)[K
remote: Compressing objects:   5% (1458/29153)[K
remote: Compressing objects:   6% (1750/29153)[K
remote: Compressing objects:   7% (2041/29153)[K
remote: Compressing objects:   8% (2333/29153)[K
remote: Compressing objects:   8% (2492/29153)[K
remote: Compressing objects:   9% (2624/29153)[K
remote: Compressing objects:  10% (2916/29153)[K
remote: Compressing objects:  11% (3207/29153)[K
remote: Compressing objects:  12% (3499/29153)[K
remote: Compressing objects:  13% (3790/29153)[K
remote: Compressing objects:  14% (4082/29153)[K
remote: Compressing objects:  15% (4373/29153)[K
remote: Compressing objects:  16% (4665/29153)[K
remote: Compressing objects:  17% (4957/29153)[K
remote: Compressing objects:  18% (5248/29153)[K
remote: Compressing objects:  19% (5540/29153)[K
remote: Compressing objects:  19% (5739/29153)[K
remote: Compressing objects:  20% (5831/29153)[K
remote: Compressing objects:  21% (6123/29153)[K
remote: Compressing objects:  22% (6414/29153)[K
remote: Compressing objects:  23% (6706/29153)[K
remote: Compressing objects:  24% (6997/29153)[K
remote: Compressing objects:  25% (7289/29153)[K
remote: Compressing objects:  26% (7580/29153)[K
remote: Compressing objects:  27% (7872/29153)[K
remote: Compressing objects:  28% (8163/29153)[K
remote: Compressing objects:  29% (8455/29153)[K
remote: Compressing objects:  30% (8746/29153)[K
remote: Compressing objects:  31% (9038/29153)[K
remote: Compressing objects:  32% (9329/29153)[K
remote: Compressing objects:  33% (9621/29153)[K
remote: Compressing objects:  34% (9913/29153)[K
remote: Compressing objects:  35% (10204/29153)[K
remote: Compressing objects:  36% (10496/29153)[K
remote: Compressing objects:  37% (10787/29153)[K
remote: Compressing objects:  38% (11079/29153)[K
remote: Compressing objects:  39% (11370/29153)[K
remote: Compressing objects:  40% (11662/29153)[K
remote: Compressing objects:  41% (11953/29153)[K
remote: Compressing objects:  42% (12245/29153)[K
remote: Compressing objects:  43% (12536/29153)[K
remote: Compressing objects:  44% (12828/29153)[K
remote: Compressing objects:  45% (13119/29153)[K
remote: Compressing objects:  46% (13411/29153)[K
remote: Compressing objects:  47% (13702/29153)[K
remote: Compressing objects:  48% (13994/29153)[K
remote: Compressing objects:  49% (14285/29153)[K
remote: Compressing objects:  50% (14577/29153)[K
remote: Compressing objects:  51% (14869/29153)[K
remote: Compressing objects:  52% (15160/29153)[K
remote: Compressing objects:  53% (15452/29153)[K
remote: Compressing objects:  54% (15743/29153)[K
remote: Compressing objects:  55% (16035/29153)[K
remote: Compressing objects:  56% (16326/29153)[K
remote: Compressing objects:  57% (16618/29153)[K
remote: Compressing objects:  58% (16909/29153)[K
remote: Compressing objects:  59% (17201/29153)[K
remote: Compressing objects:  60% (17492/29153)[K
remote: Compressing objects:  61% (17784/29153)[K
remote: Compressing objects:  62% (18075/29153)[K
remote: Compressing objects:  63% (18367/29153)[K
remote: Compressing objects:  64% (18658/29153)[K
remote: Compressing objects:  65% (18950/29153)[K
remote: Compressing objects:  66% (19241/29153)[K
remote: Compressing objects:  67% (19533/29153)[K
remote: Compressing objects:  68% (19825/29153)[K
remote: Compressing objects:  69% (20116/29153)[K
remote: Compressing objects:  70% (20408/29153)[K
remote: Compressing objects:  71% (20699/29153)[K
remote: Compressing objects:  72% (20991/29153)[K
remote: Compressing objects:  73% (21282/29153)[K
remote: Compressing objects:  74% (21574/29153)[K
remote: Compressing objects:  75% (21865/29153)[K
remote: Compressing objects:  76% (22157/29153)[K
remote: Compressing objects:  77% (22448/29153)[K
remote: Compressing objects:  78% (22740/29153)[K
remote: Compressing objects:  79% (23031/29153)[K
remote: Compressing objects:  80% (23323/29153)[K
remote: Compressing objects:  81% (23614/29153)[K
remote: Compressing objects:  82% (23906/29153)[K
remote: Compressing objects:  83% (24197/29153)[K
remote: Compressing objects:  84% (24489/29153)[K
remote: Compressing objects:  85% (24781/29153)[K
remote: Compressing objects:  86% (25072/29153)[K
remote: Compressing objects:  87% (25364/29153)[K
remote: Compressing objects:  88% (25655/29153)[K
remote: Compressing objects:  89% (25947/29153)[K
remote: Compressing objects:  90% (26238/29153)[K
remote: Compressing objects:  91% (26530/29153)[K
remote: Compressing objects:  92% (26821/29153)[K
remote: Compressing objects:  93% (27113/29153)[K
remote: Compressing objects:  94% (27404/29153)[K
remote: Compressing objects:  95% (27696/29153)[K
remote: Compressing objects:  96% (27987/29153)[K
remote: Compressing objects:  97% (28279/29153)[K
remote: Compressing objects:  98% (28570/29153)[K
remote: Compressing objects:  99% (28862/29153)[K
remote: Compressing objects: 100% (29153/29153)[K
remote: Compressing objects: 100% (29153/29153), done.[K
Receiving objects:   0% (1/104201)   
Receiving objects:   1% (1043/104201)   
Receiving objects:   2% (2085/104201)   
Receiving objects:   3% (3127/104201)   
Receiving objects:   4% (4169/104201)   
Receiving objects:   5% (5211/104201)   
Receiving objects:   6% (6253/104201)   
Receiving objects:   7% (7295/104201)   
Receiving objects:   8% (8337/104201)   
Receiving objects:   9% (9379/104201)   
Receiving objects:  10% (10421/104201)   
Receiving objects:  11% (11463/104201)   
Receiving objects:  12% (12505/104201)   
Receiving objects:  13% (13547/104201)   
Receiving objects:  14% (14589/104201)   
Receiving objects:  15% (15631/104201)   
Receiving objects:  16% (16673/104201)   
Receiving objects:  17% (17715/104201)   
Receiving objects:  18% (18757/104201)   
Receiving objects:  19% (19799/104201)   
Receiving objects:  20% (20841/104201)   
Receiving objects:  21% (21883/104201)   
Receiving objects:  22% (22925/104201)   
Receiving objects:  23% (23967/104201)   
Receiving objects:  24% (25009/104201)   
Receiving objects:  25% (26051/104201)   
Receiving objects:  26% (27093/104201)   
Receiving objects:  27% (28135/104201)   
Receiving objects:  28% (29177/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  29% (30219/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  30% (31261/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  31% (32303/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  32% (33345/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  33% (34387/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  34% (35429/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  35% (36471/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  36% (37513/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  37% (38555/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  38% (39597/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  39% (40639/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  40% (41681/104201), 12.87 MiB | 25.73 MiB/s   
Receiving objects:  40% (41692/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  41% (42723/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  42% (43765/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  43% (44807/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  44% (45849/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  45% (46891/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  46% (47933/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  47% (48975/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  48% (50017/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  49% (51059/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  50% (52101/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  51% (53143/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  52% (54185/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  53% (55227/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  54% (56269/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  55% (57311/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  56% (58353/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  57% (59395/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  58% (60437/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  59% (61479/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  60% (62521/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  61% (63563/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  62% (64605/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  63% (65647/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  64% (66689/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  65% (67731/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  66% (68773/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  67% (69815/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  68% (70857/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  69% (71899/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  70% (72941/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  71% (73983/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  72% (75025/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  73% (76067/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  74% (77109/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  75% (78151/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  76% (79193/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  77% (80235/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  78% (81277/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  79% (82319/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  80% (83361/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  81% (84403/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  82% (85445/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  83% (86487/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  84% (87529/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  85% (88571/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  86% (89613/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  87% (90655/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  88% (91697/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  89% (92739/104201), 26.20 MiB | 26.19 MiB/s   
Receiving objects:  90% (93781/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  91% (94823/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  92% (95865/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  93% (96907/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  94% (97949/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  95% (98991/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  96% (100033/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  97% (101075/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  98% (102117/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects:  99% (103159/104201), 40.59 MiB | 27.06 MiB/s   
remote: Total 104201 (delta 82834), reused 95034 (delta 74900), pack-reused 0[K
Receiving objects: 100% (104201/104201), 40.59 MiB | 27.06 MiB/s   
Receiving objects: 100% (104201/104201), 45.75 MiB | 27.17 MiB/s, done.
Resolving deltas:   0% (0/82834)   
Resolving deltas:   1% (848/82834)   
Resolving deltas:   2% (1708/82834)   
Resolving deltas:   3% (2506/82834)   
Resolving deltas:   4% (3328/82834)   
Resolving deltas:   5% (4169/82834)   
Resolving deltas:   6% (4992/82834)   
Resolving deltas:   7% (5809/82834)   
Resolving deltas:   8% (6723/82834)   
Resolving deltas:   9% (7482/82834)   
Resolving deltas:  10% (8319/82834)   
Resolving deltas:  11% (9140/82834)   
Resolving deltas:  12% (9975/82834)   
Resolving deltas:  13% (10779/82834)   
Resolving deltas:  14% (11665/82834)   
Resolving deltas:  15% (12802/82834)   
Resolving deltas:  16% (13428/82834)   
Resolving deltas:  17% (14185/82834)   
Resolving deltas:  18% (14915/82834)   
Resolving deltas:  19% (16122/82834)   
Resolving deltas:  20% (16578/82834)   
Resolving deltas:  21% (17410/82834)   
Resolving deltas:  22% (18306/82834)   
Resolving deltas:  23% (19112/82834)   
Resolving deltas:  24% (19906/82834)   
Resolving deltas:  25% (20710/82834)   
Resolving deltas:  26% (21554/82834)   
Resolving deltas:  27% (22367/82834)   
Resolving deltas:  28% (23198/82834)   
Resolving deltas:  29% (24038/82834)   
Resolving deltas:  30% (24989/82834)   
Resolving deltas:  31% (25719/82834)   
Resolving deltas:  32% (26577/82834)   
Resolving deltas:  33% (27437/82834)   
Resolving deltas:  34% (28211/82834)   
Resolving deltas:  35% (29105/82834)   
Resolving deltas:  36% (29894/82834)   
Resolving deltas:  37% (30675/82834)   
Resolving deltas:  38% (31487/82834)   
Resolving deltas:  39% (32321/82834)   
Resolving deltas:  40% (33167/82834)   
Resolving deltas:  41% (33966/82834)   
Resolving deltas:  42% (34971/82834)   
Resolving deltas:  43% (35621/82834)   
Resolving deltas:  44% (36453/82834)   
Resolving deltas:  45% (37367/82834)   
Resolving deltas:  46% (38200/82834)   
Resolving deltas:  47% (38945/82834)   
Resolving deltas:  48% (39761/82834)   
Resolving deltas:  49% (40591/82834)   
Resolving deltas:  50% (41529/82834)   
Resolving deltas:  51% (42459/82834)   
Resolving deltas:  52% (43075/82834)   
Resolving deltas:  53% (43946/82834)   
Resolving deltas:  54% (44743/82834)   
Resolving deltas:  55% (45584/82834)   
Resolving deltas:  56% (46422/82834)   
Resolving deltas:  57% (47267/82834)   
Resolving deltas:  58% (48073/82834)   
Resolving deltas:  59% (48879/82834)   
Resolving deltas:  60% (49711/82834)   
Resolving deltas:  61% (50549/82834)   
Resolving deltas:  62% (51510/82834)   
Resolving deltas:  63% (52206/82834)   
Resolving deltas:  64% (53040/82834)   
Resolving deltas:  65% (53845/82834)   
Resolving deltas:  66% (54675/82834)   
Resolving deltas:  67% (55501/82834)   
Resolving deltas:  68% (56341/82834)   
Resolving deltas:  69% (57159/82834)   
Resolving deltas:  70% (57989/82834)   
Resolving deltas:  71% (58978/82834)   
Resolving deltas:  72% (59652/82834)   
Resolving deltas:  73% (60489/82834)   
Resolving deltas:  74% (61342/82834)   
Resolving deltas:  75% (62212/82834)   
Resolving deltas:  76% (62972/82834)   
Resolving deltas:  76% (63189/82834)   
Resolving deltas:  77% (63800/82834)   
Resolving deltas:  78% (64617/82834)   
Resolving deltas:  79% (65443/82834)   
Resolving deltas:  80% (66268/82834)   
Resolving deltas:  81% (67100/82834)   
Resolving deltas:  82% (67931/82834)   
Resolving deltas:  83% (68902/82834)   
Resolving deltas:  84% (69654/82834)   
Resolving deltas:  85% (70429/82834)   
Resolving deltas:  86% (71345/82834)   
Resolving deltas:  87% (72311/82834)   
Resolving deltas:  87% (72565/82834)   
Resolving deltas:  88% (72906/82834)   
Resolving deltas:  89% (73739/82834)   
Resolving deltas:  90% (74559/82834)   
Resolving deltas:  91% (75384/82834)   
Resolving deltas:  92% (76223/82834)   
Resolving deltas:  93% (77047/82834)   
Resolving deltas:  94% (77930/82834)   
Resolving deltas:  95% (78729/82834)   
Resolving deltas:  96% (79533/82834)   
Resolving deltas:  97% (80351/82834)   
Resolving deltas:  98% (81179/82834)   
Resolving deltas:  99% (82006/82834)   
Resolving deltas: 100% (82834/82834)   
Resolving deltas: 100% (82834/82834), done.
travis_time:end:06e8b5be:start=1576667828952264314,finish=1576667838767908088,duration=9815643774,event=checkout
[0K$ cd sympy/sympy
travis_time:start:0bea25e4
[0K$ git fetch origin +refs/pull/18062/merge:
remote: Enumerating objects: 97, done.[K
remote: Counting objects:   1% (1/59)[K
remote: Counting objects:   3% (2/59)[K
remote: Counting objects:   5% (3/59)[K
remote: Counting objects:   6% (4/59)[K
remote: Counting objects:   8% (5/59)[K
remote: Counting objects:  10% (6/59)[K
remote: Counting objects:  11% (7/59)[K
remote: Counting objects:  13% (8/59)[K
remote: Counting objects:  15% (9/59)[K
remote: Counting objects:  16% (10/59)[K
remote: Counting objects:  18% (11/59)[K
remote: Counting objects:  20% (12/59)[K
remote: Counting objects:  22% (13/59)[K
remote: Counting objects:  23% (14/59)[K
remote: Counting objects:  25% (15/59)[K
remote: Counting objects:  27% (16/59)[K
remote: Counting objects:  28% (17/59)[K
remote: Counting objects:  30% (18/59)[K
remote: Counting objects:  32% (19/59)[K
remote: Counting objects:  33% (20/59)[K
remote: Counting objects:  35% (21/59)[K
remote: Counting objects:  37% (22/59)[K
remote: Counting objects:  38% (23/59)[K
remote: Counting objects:  40% (24/59)[K
remote: Counting objects:  42% (25/59)[K
remote: Counting objects:  44% (26/59)[K
remote: Counting objects:  45% (27/59)[K
remote: Counting objects:  47% (28/59)[K
remote: Counting objects:  49% (29/59)[K
remote: Counting objects:  50% (30/59)[K
remote: Counting objects:  52% (31/59)[K
remote: Counting objects:  54% (32/59)[K
remote: Counting objects:  55% (33/59)[K
remote: Counting objects:  57% (34/59)[K
remote: Counting objects:  59% (35/59)[K
remote: Counting objects:  61% (36/59)[K
remote: Counting objects:  62% (37/59)[K
remote: Counting objects:  64% (38/59)[K
remote: Counting objects:  66% (39/59)[K
remote: Counting objects:  67% (40/59)[K
remote: Counting objects:  69% (41/59)[K
remote: Counting objects:  71% (42/59)[K
remote: Counting objects:  72% (43/59)[K
remote: Counting objects:  74% (44/59)[K
remote: Counting objects:  76% (45/59)[K
remote: Counting objects:  77% (46/59)[K
remote: Counting objects:  79% (47/59)[K
remote: Counting objects:  81% (48/59)[K
remote: Counting objects:  83% (49/59)[K
remote: Counting objects:  84% (50/59)[K
remote: Counting objects:  86% (51/59)[K
remote: Counting objects:  88% (52/59)[K
remote: Counting objects:  89% (53/59)[K
remote: Counting objects:  91% (54/59)
remote: Counting objects:  93% (55/59)[K
remote: Counting objects:  94% (56/59)[K
remote: Counting objects:  96% (57/59)[K
remote: Counting objects:  98% (58/59)[K
remote: Counting objects: 100% (59/59)[K
remote: Counting objects: 100% (59/59), done.[K
remote: Compressing objects:  11% (1/9)[K
remote: Compressing objects:  22% (2/9)[K
remote: Compressing objects:  33% (3/9)[K
remote: Compressing objects:  44% (4/9)[K
remote: Compressing objects:  55% (5/9)[K
remote: Compressing objects:  66% (6/9)[K
remote: Compressing objects:  77% (7/9)[K
remote: Compressing objects:  88% (8/9)[K
remote: Compressing objects: 100% (9/9)[K
remote: Compressing objects: 100% (9/9), done.[K
remote: Total 17 (delta 14), reused 10 (delta 8), pack-reused 0[K
Unpacking objects:   5% (1/17)   
Unpacking objects:  11% (2/17)   
Unpacking objects:  17% (3/17)   
Unpacking objects:  23% (4/17)   
Unpacking objects:  29% (5/17)   
Unpacking objects:  35% (6/17)   
Unpacking objects:  41% (7/17)   
Unpacking objects:  47% (8/17)   
Unpacking objects:  52% (9/17)   
Unpacking objects:  58% (10/17)   
Unpacking objects:  64% (11/17)   
Unpacking objects:  70% (12/17)   
Unpacking objects:  76% (13/17)   
Unpacking objects:  82% (14/17)   
Unpacking objects:  88% (15/17)   
Unpacking objects:  94% (16/17)   
Unpacking objects: 100% (17/17)   
Unpacking objects: 100% (17/17), done.
From https://github.com/sympy/sympy
 * branch                refs/pull/18062/merge -> FETCH_HEAD
travis_time:end:0bea25e4:start=1576667838771382526,finish=1576667839739680618,duration=968298092,event=checkout
[0K$ git checkout -qf FETCH_HEAD
travis_fold:end:git.checkout
[0K
travis_time:end:0bea25e4:start=1576667838771382526,finish=1576667839888365254,duration=1116982728,event=checkout
[0Ktravis_time:start:1ff4331c
[0K
[33;1mSetting environment variables from .travis.yml[0m
$ export TEST_OPT_DEPENDENCY="tensorflow<2 python=3"
$ export TEST_TENSORFLOW_1=true

travis_time:end:1ff4331c:start=1576667839891142265,finish=1576667839897246576,duration=6104311,event=env
[0Ktravis_time:start:1ff80f60
[0K$ source ~/virtualenv/python3.6/bin/activate
travis_time:end:1ff80f60:start=1576667839900128669,finish=1576667839905026468,duration=4897799,event=
[0K$ python --version
Python 3.6.3
$ pip --version
pip 9.0.1 from /home/travis/virtualenv/python3.6.3/lib/python3.6/site-packages (python 3.6)
travis_fold:start:before_install.1
[0Ktravis_time:start:03e7c323
[0K$ set -e
travis_time:end:03e7c323:start=1576667840592514067,finish=1576667840594690715,duration=2176648,event=before_install
[0Ktravis_fold:end:before_install.1
[0Ktravis_fold:start:before_install.2
[0Ktravis_time:start:00273868
[0K$ python -c "import fcntl; fcntl.fcntl(1, fcntl.F_SETFL, 0)"
travis_time:end:00273868:start=1576667840597937976,finish=1576667840613120728,duration=15182752,event=before_install
[0Ktravis_fold:end:before_install.2
[0Ktravis_fold:start:before_install.3
[0Ktravis_time:start:2fa57d2f
[0K$ if [[ "${FASTCACHE}" != "false" ]]; then pip install fastcache; fi
Collecting fastcache
  Downloading https://files.pythonhosted.org/packages/5f/a3/b280cba4b4abfe5f5bdc643e6c9d81bf3b9dc2148a11e5df06b6ba85a560/fastcache-1.1.0.tar.gz
Building wheels for collected packages: fastcache
  Running setup.py bdist_wheel for fastcache ... [?25l- \ done
[?25h  Stored in directory: /home/travis/.cache/pip/wheels/6a/80/bf/30024738b03fa5aa521e2a2ac952a8d77d0c65e68d92bcd3b6
Successfully built fastcache
Installing collected packages: fastcache
Successfully installed fastcache-1.1.0
travis_time:end:2fa57d2f:start=1576667840616145445,finish=1576667843360659671,duration=2744514226,event=before_install
[0Ktravis_fold:end:before_install.3
[0Ktravis_fold:start:before_install.4
[0Ktravis_time:start:01e52ef0
[0K$ if [[ "${TEST_COVERAGE}" == "true" ]]; then pip install coverage; coverage debug sys; fi
travis_time:end:01e52ef0:start=1576667843364117931,finish=1576667843366218989,duration=2101058,event=before_install
[0Ktravis_fold:end:before_install.4
[0Ktravis_fold:start:before_install.5
[0Ktravis_time:start:144f6f1e
[0K$ if [[ "${TEST_FLAKE8}" == "true" ]]; then pip install flake8; flake8 sympy; fi
travis_time:end:144f6f1e:start=1576667843369285155,finish=1576667843371388563,duration=2103408,event=before_install
[0Ktravis_fold:end:before_install.5
[0Ktravis_fold:start:before_install.6
[0Ktravis_time:start:14a8c17a
[0K$ if [ "$TRAVIS_PYTHON_VERSION" == "3.8" ]; then pip uninstall -y Cython; fi
travis_time:end:14a8c17a:start=1576667843374453807,finish=1576667843376428138,duration=1974331,event=before_install
[0Ktravis_fold:end:before_install.6
[0Ktravis_fold:start:before_install.7
[0Ktravis_time:start:219b0bdd
[0K$ if [[ -n "${TEST_OPT_DEPENDENCY}" ]]; then
  # We do this conditionally because it saves us some downloading if the
  # version is the same.
      deactivate; # Deactivate the Travis virtualenv
      if [[ "$TRAVIS_PYTHON_VERSION" == "2.7" ]]; then
        wget https://repo.continuum.io/miniconda/Miniconda2-latest-Linux-x86_64.sh -q -O miniconda.sh;
      else
        wget https://repo.continuum.io/miniconda/Miniconda3-latest-Linux-x86_64.sh -q -O miniconda.sh;
      fi
      bash miniconda.sh -b -p $HOME/miniconda;
      export PATH="$HOME/miniconda/bin:$PATH";
      hash -r;
      conda config --set always_yes yes --set changeps1 no;
      conda update -q conda;
      conda config --prepend channels conda-forge --prepend channels symengine/label/dev;
  
      conda info -a;
      conda create -q -n test-environment ${TEST_OPT_DEPENDENCY};
      source activate test-environment;
      export CPATH=$CONDA_PREFIX/include;
      export LIBRARY_PATH=$CONDA_PREFIX/lib;
      export LD_LIBRARY_PATH=$CONDA_PREFIX/lib;
      conda clean --all;
      if [[ "$TEST_SAGE" == "true" ]]; then
          # Use a separate environment because sage downgrades matplotlib
          conda create -c conda-forge/label/cf201901 -n sage sagelib mpmath "ipython>=5.5.0,<6";
          conda clean --all;
      fi
  elif [ "$TRAVIS_PYTHON_VERSION" != "pypy" ]; then
      pip list | grep "numpy" && pip uninstall -y numpy;
  fi
  
PREFIX=/home/travis/miniconda
Unpacking payload ...

  0%|                                                    | 0/35 [00:00<?, ?it/s]
Extracting : readline-7.0-h7b6447c_5.conda:   0%|        | 0/35 [00:00<?, ?it/s]
Extracting : readline-7.0-h7b6447c_5.conda:   3%| | 1/35 [00:00<00:04,  8.39it/s]
Extracting : pyopenssl-19.0.0-py37_0.conda:   3%| | 1/35 [00:00<00:04,  8.39it/s]
Extracting : libstdcxx-ng-9.1.0-hdf63c60_0.conda:   6%| | 2/35 [00:00<00:03,  8.39it/s]
Extracting : libstdcxx-ng-9.1.0-hdf63c60_0.conda:   9%| | 3/35 [00:00<00:03,  8.49it/s]
Extracting : ruamel_yaml-0.15.46-py37h14c3975_0.conda:   9%| | 3/35 [00:00<00:03,  8.49it/s]
Extracting : ncurses-6.1-he6710b0_1.conda:  11%| | 4/35 [00:00<00:03,  8.49it/s]            
Extracting : zlib-1.2.11-h7b6447c_3.conda:  14%|â–| 5/35 [00:00<00:03,  8.49it/s]
Extracting : xz-5.2.4-h14c3975_4.conda:  17%|â–‹   | 6/35 [00:00<00:03,  8.49it/s]
Extracting : xz-5.2.4-h14c3975_4.conda:  20%|â–Š   | 7/35 [00:00<00:02, 10.94it/s]
Extracting : tqdm-4.36.1-py_0.conda:  20%|â–ˆâ–     | 7/35 [00:00<00:02, 10.94it/s]
Extracting : chardet-3.0.4-py37_1003.conda:  23%|â–| 8/35 [00:00<00:02, 10.94it/s]
Extracting : yaml-0.1.7-had09818_2.conda:  26%|â–Œ | 9/35 [00:00<00:02, 10.94it/s] 
Extracting : yaml-0.1.7-had09818_2.conda:  29%|â–Ž| 10/35 [00:00<00:01, 12.70it/s]
Extracting : conda-package-handling-1.6.0-py37h7b6447c_0.conda:  29%|â–Ž| 10/35 [00:00<00:01, 12.70it/s]
Extracting : libedit-3.1.20181209-hc058e9b_0.conda:  31%|â–Ž| 11/35 [00:00<00:01, 12.70it/s]            
Extracting : libffi-3.2.1-hd88cf55_4.conda:  34%|â–Ž| 12/35 [00:00<00:01, 12.70it/s]        
Extracting : libffi-3.2.1-hd88cf55_4.conda:  37%|â–Ž| 13/35 [00:00<00:01, 14.75it/s]
Extracting : requests-2.22.0-py37_0.conda:  37%|â–Ž| 13/35 [00:00<00:01, 14.75it/s] 
Extracting : idna-2.8-py37_0.conda:  40%|â–ˆâ–ˆâ–Š    | 14/35 [00:00<00:01, 14.75it/s] 
Extracting : libgcc-ng-9.1.0-hdf63c60_0.conda:  43%|â–| 15/35 [00:00<00:01, 14.75it/s]
Extracting : libgcc-ng-9.1.0-hdf63c60_0.conda:  46%|â–| 16/35 [00:00<00:01, 14.13it/s]
Extracting : pycosat-0.6.3-py37h14c3975_0.conda:  46%|â–| 16/35 [00:00<00:01, 14.13it/s]
Extracting : urllib3-1.24.2-py37_0.conda:  49%|â–| 17/35 [00:01<00:01, 14.13it/s]       
Extracting : python-3.7.4-h265db76_1.conda:  51%|â–Œ| 18/35 [00:01<00:01, 14.13it/s]
Extracting : python-3.7.4-h265db76_1.conda:  54%|â–Œ| 19/35 [00:01<00:01, 10.53it/s]
Extracting : tk-8.6.8-hbc83047_0.conda:  54%|â–ˆâ–‹ | 19/35 [00:01<00:01, 10.53it/s]  
Extracting : pycparser-2.19-py37_0.conda:  57%|â–Œ| 20/35 [00:01<00:01, 10.53it/s]
Extracting : _libgcc_mutex-0.1-main.conda:  60%|â–Œ| 21/35 [00:01<00:01, 10.53it/s]
Extracting : six-1.12.0-py37_0.conda:  63%|â–ˆâ–ˆâ–ˆâ– | 22/35 [00:01<00:01, 10.53it/s] 
Extracting : setuptools-41.4.0-py37_0.tar.bz2:  66%|â–‹| 23/35 [00:01<00:01, 10.53it/s]
Extracting : setuptools-41.4.0-py37_0.tar.bz2:  69%|â–‹| 24/35 [00:01<00:00, 13.57it/s]
Extracting : openssl-1.1.1d-h7b6447c_3.tar.bz2:  69%|â–‹| 24/35 [00:02<00:00, 13.57it/s]
Extracting : asn1crypto-1.2.0-py37_0.tar.bz2:  71%|â–‹| 25/35 [00:02<00:00, 13.57it/s]  
Extracting : pysocks-1.7.1-py37_0.tar.bz2:  74%|â–‹| 26/35 [00:02<00:00, 13.57it/s]   
Extracting : pysocks-1.7.1-py37_0.tar.bz2:  77%|â–Š| 27/35 [00:02<00:00,  9.82it/s]
Extracting : sqlite-3.30.0-h7b6447c_0.tar.bz2:  77%|â–Š| 27/35 [00:02<00:00,  9.82it/s]
Extracting : cffi-1.13.0-py37h2e261b9_0.tar.bz2:  80%|â–Š| 28/35 [00:02<00:00,  9.82it/s]
Extracting : pip-19.3.1-py37_0.tar.bz2:  83%|â–ˆâ–ˆâ–| 29/35 [00:02<00:00,  9.82it/s]       
Extracting : pip-19.3.1-py37_0.tar.bz2:  86%|â–ˆâ–ˆâ–Œ| 30/35 [00:02<00:00, 10.61it/s]
Extracting : ca-certificates-2019.10.16-0.tar.bz2:  86%|â–Š| 30/35 [00:02<00:00, 10.61it/s]
Extracting : certifi-2019.9.11-py37_0.tar.bz2:  89%|â–‰| 31/35 [00:02<00:00, 10.61it/s]    
Extracting : conda-4.7.12-py37_0.tar.bz2:  91%|â–‰| 32/35 [00:02<00:00, 10.61it/s]     
Extracting : conda-4.7.12-py37_0.tar.bz2:  94%|â–‰| 33/35 [00:02<00:00, 10.63it/s]
Extracting : cryptography-2.8-py37h1ba5d50_0.tar.bz2:  94%|â–‰| 33/35 [00:02<00:00, 10.63it/s]
Extracting : wheel-0.33.6-py37_0.tar.bz2:  97%|â–‰| 34/35 [00:02<00:00, 10.63it/s]            
                                                                                
Collecting package metadata (current_repodata.json): - done
Solving environment: | / done

## Package Plan ##

  environment location: /home/travis/miniconda

  added / updated specs:
    - _libgcc_mutex==0.1=main
    - asn1crypto==1.2.0=py37_0
    - ca-certificates==2019.10.16=0
    - certifi==2019.9.11=py37_0
    - cffi==1.13.0=py37h2e261b9_0
    - chardet==3.0.4=py37_1003
    - conda-package-handling==1.6.0=py37h7b6447c_0
    - conda==4.7.12=py37_0
    - cryptography==2.8=py37h1ba5d50_0
    - idna==2.8=py37_0
    - libedit==3.1.20181209=hc058e9b_0
    - libffi==3.2.1=hd88cf55_4
    - libgcc-ng==9.1.0=hdf63c60_0
    - libstdcxx-ng==9.1.0=hdf63c60_0
    - ncurses==6.1=he6710b0_1
    - openssl==1.1.1d=h7b6447c_3
    - pip==19.3.1=py37_0
    - pycosat==0.6.3=py37h14c3975_0
    - pycparser==2.19=py37_0
    - pyopenssl==19.0.0=py37_0
    - pysocks==1.7.1=py37_0
    - python==3.7.4=h265db76_1
    - readline==7.0=h7b6447c_5
    - requests==2.22.0=py37_0
    - ruamel_yaml==0.15.46=py37h14c3975_0
    - setuptools==41.4.0=py37_0
    - six==1.12.0=py37_0
    - sqlite==3.30.0=h7b6447c_0
    - tk==8.6.8=hbc83047_0
    - tqdm==4.36.1=py_0
    - urllib3==1.24.2=py37_0
    - wheel==0.33.6=py37_0
    - xz==5.2.4=h14c3975_4
    - yaml==0.1.7=had09818_2
    - zlib==1.2.11=h7b6447c_3


The following NEW packages will be INSTALLED:

  _libgcc_mutex      pkgs/main/linux-64::_libgcc_mutex-0.1-main
  asn1crypto         pkgs/main/linux-64::asn1crypto-1.2.0-py37_0
  ca-certificates    pkgs/main/linux-64::ca-certificates-2019.10.16-0
  certifi            pkgs/main/linux-64::certifi-2019.9.11-py37_0
  cffi               pkgs/main/linux-64::cffi-1.13.0-py37h2e261b9_0
  chardet            pkgs/main/linux-64::chardet-3.0.4-py37_1003
  conda              pkgs/main/linux-64::conda-4.7.12-py37_0
  conda-package-han~ pkgs/main/linux-64::conda-package-handling-1.6.0-py37h7b6447c_0
  cryptography       pkgs/main/linux-64::cryptography-2.8-py37h1ba5d50_0
  idna               pkgs/main/linux-64::idna-2.8-py37_0
  libedit            pkgs/main/linux-64::libedit-3.1.20181209-hc058e9b_0
  libffi             pkgs/main/linux-64::libffi-3.2.1-hd88cf55_4
  libgcc-ng          pkgs/main/linux-64::libgcc-ng-9.1.0-hdf63c60_0
  libstdcxx-ng       pkgs/main/linux-64::libstdcxx-ng-9.1.0-hdf63c60_0
  ncurses            pkgs/main/linux-64::ncurses-6.1-he6710b0_1
  openssl            pkgs/main/linux-64::openssl-1.1.1d-h7b6447c_3
  pip                pkgs/main/linux-64::pip-19.3.1-py37_0
  pycosat            pkgs/main/linux-64::pycosat-0.6.3-py37h14c3975_0
  pycparser          pkgs/main/linux-64::pycparser-2.19-py37_0
  pyopenssl          pkgs/main/linux-64::pyopenssl-19.0.0-py37_0
  pysocks            pkgs/main/linux-64::pysocks-1.7.1-py37_0
  python             pkgs/main/linux-64::python-3.7.4-h265db76_1
  readline           pkgs/main/linux-64::readline-7.0-h7b6447c_5
  requests           pkgs/main/linux-64::requests-2.22.0-py37_0
  ruamel_yaml        pkgs/main/linux-64::ruamel_yaml-0.15.46-py37h14c3975_0
  setuptools         pkgs/main/linux-64::setuptools-41.4.0-py37_0
  six                pkgs/main/linux-64::six-1.12.0-py37_0
  sqlite             pkgs/main/linux-64::sqlite-3.30.0-h7b6447c_0
  tk                 pkgs/main/linux-64::tk-8.6.8-hbc83047_0
  tqdm               pkgs/main/noarch::tqdm-4.36.1-py_0
  urllib3            pkgs/main/linux-64::urllib3-1.24.2-py37_0
  wheel              pkgs/main/linux-64::wheel-0.33.6-py37_0
  xz                 pkgs/main/linux-64::xz-5.2.4-h14c3975_4
  yaml               pkgs/main/linux-64::yaml-0.1.7-had09818_2
  zlib               pkgs/main/linux-64::zlib-1.2.11-h7b6447c_3


Preparing transaction: \ | / done
Executing transaction: \ | / - \ done
installation finished.
Collecting package metadata (current_repodata.json): ...working... done
Solving environment: ...working... done

## Package Plan ##

  environment location: /home/travis/miniconda

  added / updated specs:
    - conda


The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    ca-certificates-2019.11.27 |                0         132 KB
    certifi-2019.11.28         |           py37_0         156 KB
    cffi-1.13.2                |   py37h2e261b9_0         225 KB
    conda-4.8.0                |           py37_1         2.8 MB
    pyopenssl-19.1.0           |           py37_0          87 KB
    requests-2.22.0            |           py37_1          90 KB
    setuptools-42.0.2          |           py37_0         646 KB
    six-1.13.0                 |           py37_0          27 KB
    sqlite-3.30.1              |       h7b6447c_0         1.9 MB
    tqdm-4.40.2                |             py_0          53 KB
    urllib3-1.25.7             |           py37_0         165 KB
    ------------------------------------------------------------
                                           Total:         6.3 MB

The following packages will be UPDATED:

  ca-certificates                              2019.10.16-0 --> 2019.11.27-0
  certifi                                  2019.9.11-py37_0 --> 2019.11.28-py37_0
  cffi                                1.13.0-py37h2e261b9_0 --> 1.13.2-py37h2e261b9_0
  conda                                       4.7.12-py37_0 --> 4.8.0-py37_1
  pyopenssl                                   19.0.0-py37_0 --> 19.1.0-py37_0
  requests                                    2.22.0-py37_0 --> 2.22.0-py37_1
  setuptools                                  41.4.0-py37_0 --> 42.0.2-py37_0
  six                                         1.12.0-py37_0 --> 1.13.0-py37_0
  sqlite                                  3.30.0-h7b6447c_0 --> 3.30.1-h7b6447c_0
  tqdm                                          4.36.1-py_0 --> 4.40.2-py_0
  urllib3                                     1.24.2-py37_0 --> 1.25.7-py37_0


Preparing transaction: ...working... done
Verifying transaction: ...working... done
Executing transaction: ...working... done

     active environment : None
       user config file : /home/travis/.condarc
 populated config files : /home/travis/.condarc
          conda version : 4.8.0
    conda-build version : not installed
         python version : 3.7.4.final.0
       virtual packages : __glibc=2.19
       base environment : /home/travis/miniconda  (writable)
           channel URLs : https://conda.anaconda.org/symengine/label/dev/linux-64
                          https://conda.anaconda.org/symengine/label/dev/noarch
                          https://conda.anaconda.org/conda-forge/linux-64
                          https://conda.anaconda.org/conda-forge/noarch
                          https://repo.anaconda.com/pkgs/main/linux-64
                          https://repo.anaconda.com/pkgs/main/noarch
                          https://repo.anaconda.com/pkgs/r/linux-64
                          https://repo.anaconda.com/pkgs/r/noarch
          package cache : /home/travis/miniconda/pkgs
                          /home/travis/.conda/pkgs
       envs directories : /home/travis/miniconda/envs
                          /home/travis/.conda/envs
               platform : linux-64
             user-agent : conda/4.8.0 requests/2.22.0 CPython/3.7.4 Linux/4.4.0-101-generic ubuntu/14.04.5 glibc/2.19
                UID:GID : 2000:2000
             netrc file : None
           offline mode : False

# conda environments:
#
base                  *  /home/travis/miniconda

sys.version: 3.7.4 (default, Aug 13 2019, 20:35:49) 
...
sys.prefix: /home/travis/miniconda
sys.executable: /home/travis/miniconda/bin/python
conda location: /home/travis/miniconda/lib/python3.7/site-packages/conda
conda-build: None
conda-env: /home/travis/miniconda/bin/conda-env
user site dirs: 

CIO_TEST: <not set>
CONDA_ROOT: /home/travis/miniconda
GEM_PATH: /home/travis/.rvm/gems/ruby-2.4.1:/home/travis/.rvm/gems/ruby-2.4.1@global
GOPATH: /home/travis/gopath
MANPATH: /home/travis/.nvm/versions/node/v8.9.1/share/man:/home/travis/.kiex/elixirs/elixir-1.4.5/man:/home/travis/.rvm/rubies/ruby-2.4.1/share/man:/usr/local/man:/usr/local/cmake-3.9.2/man:/usr/local/clang-5.0.0/share/man:/usr/local/share/man:/usr/share/man:/home/travis/.rvm/man
PATH: /home/travis/miniconda/bin:/home/travis/bin:/home/travis/.local/bin:/opt/pyenv/shims:/home/travis/.phpenv/shims:/home/travis/perl5/perlbrew/bin:/home/travis/.nvm/versions/node/v8.9.1/bin:/home/travis/.kiex/elixirs/elixir-1.4.5/bin:/home/travis/.kiex/bin:/home/travis/.rvm/gems/ruby-2.4.1/bin:/home/travis/.rvm/gems/ruby-2.4.1@global/bin:/home/travis/.rvm/rubies/ruby-2.4.1/bin:/home/travis/gopath/bin:/home/travis/.gimme/versions/go1.7.4.linux.amd64/bin:/usr/local/phantomjs/bin:/usr/local/phantomjs:/usr/local/neo4j-3.2.7/bin:/usr/local/maven-3.5.2/bin:/usr/local/cmake-3.9.2/bin:/usr/local/clang-5.0.0/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/home/travis/.rvm/bin:/home/travis/.phpenv/bin:/opt/pyenv/bin:/home/travis/.yarn/bin
PYTHON_CFLAGS: -g -fstack-protector --param=ssp-buffer-size=4 -Wformat -Werror=format-security
PYTHON_CONFIGURE_OPTS: --enable-unicode=ucs4 --with-wide-unicode --enable-shared --enable-ipv6 --enable-loadable-sqlite-extensions --with-computed-gotos
REQUESTS_CA_BUNDLE: <not set>
SSL_CERT_FILE: <not set>
TRAVIS_APT_PROXY: <set>
rvm_bin_path: /home/travis/.rvm/bin
rvm_path: /home/travis/.rvm

Collecting package metadata (current_repodata.json): ...working... done
Solving environment: ...working... failed with repodata from current_repodata.json, will retry with next repodata source.
Collecting package metadata (repodata.json): ...working... done
Solving environment: ...working... done

## Package Plan ##

  environment location: /home/travis/miniconda/envs/test-environment

  added / updated specs:
    - python=3
    - tensorflow[version='<2']


The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    _libgcc_mutex-0.1          |             main           2 KB  conda-forge
    absl-py-0.8.1              |           py37_0         158 KB  conda-forge
    astor-0.7.1                |             py_0          22 KB  conda-forge
    bzip2-1.0.8                |       h516909a_2         396 KB  conda-forge
    c-ares-1.15.0              |    h516909a_1001         100 KB  conda-forge
    ca-certificates-2019.11.28 |       hecc5488_0         145 KB  conda-forge
    certifi-2019.11.28         |           py37_0         148 KB  conda-forge
    gast-0.3.2                 |             py_0          11 KB  conda-forge
    grpcio-1.23.0              |   py37he9ae1f9_0         1.1 MB  conda-forge
    h5py-2.10.0                |nompi_py37h513d04c_101         1.2 MB  conda-forge
    hdf5-1.10.5                |nompi_h3c11f04_1104         3.1 MB  conda-forge
    keras-applications-1.0.8   |             py_1          30 KB  conda-forge
    keras-preprocessing-1.1.0  |             py_0          33 KB  conda-forge
    krb5-1.16.4                |       h2fd8d38_0         1.4 MB  conda-forge
    ld_impl_linux-64-2.33.1    |       h53a641e_7         653 KB  conda-forge
    libblas-3.8.0              |      14_openblas          10 KB  conda-forge
    libcblas-3.8.0             |      14_openblas          10 KB  conda-forge
    libcurl-7.65.3             |       hda55be3_0         575 KB  conda-forge
    libedit-3.1.20170329       |    hf8c457e_1001         172 KB  conda-forge
    libffi-3.2.1               |    he1b5a44_1006          46 KB  conda-forge
    libgcc-ng-9.2.0            |       hdf63c60_0         8.6 MB  conda-forge
    libgfortran-ng-7.3.0       |       hdf63c60_2         1.7 MB  conda-forge
    liblapack-3.8.0            |      14_openblas          10 KB  conda-forge
    libopenblas-0.3.7          |       h5ec1e0e_5         7.6 MB  conda-forge
    libpng-1.6.37              |       hed695b0_0         343 KB  conda-forge
    libprotobuf-3.8.0          |       h8b12597_0         4.7 MB  conda-forge
    libssh2-1.8.2              |       h22169c7_2         257 KB  conda-forge
    libstdcxx-ng-9.2.0         |       hdf63c60_0         4.5 MB  conda-forge
    markdown-3.1.1             |             py_0          60 KB  conda-forge
    mock-3.0.5                 |           py37_0          44 KB  conda-forge
    ncurses-6.1                |    hf484d3e_1002         1.3 MB  conda-forge
    numpy-1.17.3               |   py37h95a1406_0         5.1 MB  conda-forge
    openssl-1.1.1d             |       h516909a_0         2.1 MB  conda-forge
    pip-19.3.1                 |           py37_0         1.9 MB  conda-forge
    protobuf-3.8.0             |   py37he1b5a44_2         679 KB  conda-forge
    python-3.7.3               |       h357f687_2        35.3 MB  conda-forge
    readline-8.0               |       hf8c457e_0         441 KB  conda-forge
    scipy-1.3.3                |   py37h921218d_0        18.0 MB  conda-forge
    setuptools-42.0.2          |           py37_0         636 KB  conda-forge
    six-1.13.0                 |           py37_0          22 KB  conda-forge
    sqlite-3.30.1              |       hcee41ef_0         2.0 MB  conda-forge
    tensorboard-1.13.1         |           py37_0         3.3 MB  conda-forge
    tensorflow-1.13.1          |       h5ece82f_5          22 KB  conda-forge
    tensorflow-base-1.13.1     |   py37h5ece82f_5        74.0 MB  conda-forge
    tensorflow-estimator-1.13.0|             py_0         205 KB
    termcolor-1.1.0            |             py_2           6 KB  conda-forge
    tk-8.6.10                  |       hed695b0_0         3.2 MB  conda-forge
    werkzeug-0.16.0            |             py_0         259 KB  conda-forge
    wheel-0.33.6               |           py37_0          35 KB  conda-forge
    xz-5.2.4                   |    h14c3975_1001         366 KB  conda-forge
    zlib-1.2.11                |    h516909a_1006         105 KB  conda-forge
    ------------------------------------------------------------
                                           Total:       185.7 MB

The following NEW packages will be INSTALLED:

  _libgcc_mutex      conda-forge/linux-64::_libgcc_mutex-0.1-main
  absl-py            conda-forge/linux-64::absl-py-0.8.1-py37_0
  astor              conda-forge/noarch::astor-0.7.1-py_0
  bzip2              conda-forge/linux-64::bzip2-1.0.8-h516909a_2
  c-ares             conda-forge/linux-64::c-ares-1.15.0-h516909a_1001
  ca-certificates    conda-forge/linux-64::ca-certificates-2019.11.28-hecc5488_0
  certifi            conda-forge/linux-64::certifi-2019.11.28-py37_0
  gast               conda-forge/noarch::gast-0.3.2-py_0
  grpcio             conda-forge/linux-64::grpcio-1.23.0-py37he9ae1f9_0
  h5py               conda-forge/linux-64::h5py-2.10.0-nompi_py37h513d04c_101
  hdf5               conda-forge/linux-64::hdf5-1.10.5-nompi_h3c11f04_1104
  keras-applications conda-forge/noarch::keras-applications-1.0.8-py_1
  keras-preprocessi~ conda-forge/noarch::keras-preprocessing-1.1.0-py_0
  krb5               conda-forge/linux-64::krb5-1.16.4-h2fd8d38_0
  ld_impl_linux-64   conda-forge/linux-64::ld_impl_linux-64-2.33.1-h53a641e_7
  libblas            conda-forge/linux-64::libblas-3.8.0-14_openblas
  libcblas           conda-forge/linux-64::libcblas-3.8.0-14_openblas
  libcurl            conda-forge/linux-64::libcurl-7.65.3-hda55be3_0
  libedit            conda-forge/linux-64::libedit-3.1.20170329-hf8c457e_1001
  libffi             conda-forge/linux-64::libffi-3.2.1-he1b5a44_1006
  libgcc-ng          conda-forge/linux-64::libgcc-ng-9.2.0-hdf63c60_0
  libgfortran-ng     conda-forge/linux-64::libgfortran-ng-7.3.0-hdf63c60_2
  liblapack          conda-forge/linux-64::liblapack-3.8.0-14_openblas
  libopenblas        conda-forge/linux-64::libopenblas-0.3.7-h5ec1e0e_5
  libpng             conda-forge/linux-64::libpng-1.6.37-hed695b0_0
  libprotobuf        conda-forge/linux-64::libprotobuf-3.8.0-h8b12597_0
  libssh2            conda-forge/linux-64::libssh2-1.8.2-h22169c7_2
  libstdcxx-ng       conda-forge/linux-64::libstdcxx-ng-9.2.0-hdf63c60_0
  markdown           conda-forge/noarch::markdown-3.1.1-py_0
  mock               conda-forge/linux-64::mock-3.0.5-py37_0
  ncurses            conda-forge/linux-64::ncurses-6.1-hf484d3e_1002
  numpy              conda-forge/linux-64::numpy-1.17.3-py37h95a1406_0
  openssl            conda-forge/linux-64::openssl-1.1.1d-h516909a_0
  pip                conda-forge/linux-64::pip-19.3.1-py37_0
  protobuf           conda-forge/linux-64::protobuf-3.8.0-py37he1b5a44_2
  python             conda-forge/linux-64::python-3.7.3-h357f687_2
  readline           conda-forge/linux-64::readline-8.0-hf8c457e_0
  scipy              conda-forge/linux-64::scipy-1.3.3-py37h921218d_0
  setuptools         conda-forge/linux-64::setuptools-42.0.2-py37_0
  six                conda-forge/linux-64::six-1.13.0-py37_0
  sqlite             conda-forge/linux-64::sqlite-3.30.1-hcee41ef_0
  tensorboard        conda-forge/linux-64::tensorboard-1.13.1-py37_0
  tensorflow         conda-forge/linux-64::tensorflow-1.13.1-h5ece82f_5
  tensorflow-base    conda-forge/linux-64::tensorflow-base-1.13.1-py37h5ece82f_5
  tensorflow-estima~ pkgs/main/noarch::tensorflow-estimator-1.13.0-py_0
  termcolor          conda-forge/noarch::termcolor-1.1.0-py_2
  tk                 conda-forge/linux-64::tk-8.6.10-hed695b0_0
  werkzeug           conda-forge/noarch::werkzeug-0.16.0-py_0
  wheel              conda-forge/linux-64::wheel-0.33.6-py37_0
  xz                 conda-forge/linux-64::xz-5.2.4-h14c3975_1001
  zlib               conda-forge/linux-64::zlib-1.2.11-h516909a_1006


Preparing transaction: ...working... done
Verifying transaction: ...working... done
Executing transaction: ...working... done
Cache location: /home/travis/miniconda/pkgs
Will remove the following tarballs:

/home/travis/miniconda/pkgs
---------------------------
xz-5.2.4-h14c3975_1001.tar.bz2               366 KB
six-1.13.0-py37_0.tar.bz2                     22 KB
krb5-1.16.4-h2fd8d38_0.tar.bz2               1.4 MB
zlib-1.2.11-h516909a_1006.tar.bz2            105 KB
markdown-3.1.1-py_0.tar.bz2                   60 KB
readline-7.0-h7b6447c_5.conda                324 KB
setuptools-41.4.0-py37_0.tar.bz2             651 KB
openssl-1.1.1d-h7b6447c_3.tar.bz2            3.7 MB
tensorflow-1.13.1-h5ece82f_5.tar.bz2          22 KB
tensorflow-base-1.13.1-py37h5ece82f_5.tar.bz2    74.0 MB
pyopenssl-19.0.0-py37_0.conda                 84 KB
h5py-2.10.0-nompi_py37h513d04c_101.tar.bz2     1.2 MB
setuptools-42.0.2-py37_0.tar.bz2             636 KB
mock-3.0.5-py37_0.tar.bz2                     44 KB
libstdcxx-ng-9.1.0-hdf63c60_0.conda          3.1 MB
libffi-3.2.1-he1b5a44_1006.tar.bz2            46 KB
asn1crypto-1.2.0-py37_0.tar.bz2              162 KB
ruamel_yaml-0.15.46-py37h14c3975_0.conda     237 KB
ncurses-6.1-he6710b0_1.conda                 777 KB
readline-8.0-hf8c457e_0.tar.bz2              441 KB
numpy-1.17.3-py37h95a1406_0.tar.bz2          5.1 MB
zlib-1.2.11-h7b6447c_3.conda                 103 KB
python-3.7.3-h357f687_2.tar.bz2             35.3 MB
certifi-2019.11.28-py37_0.tar.bz2            148 KB
xz-5.2.4-h14c3975_4.conda                    283 KB
libcblas-3.8.0-14_openblas.tar.bz2            10 KB
libpng-1.6.37-hed695b0_0.tar.bz2             343 KB
tqdm-4.36.1-py_0.conda                        50 KB
ca-certificates-2019.11.28-hecc5488_0.tar.bz2     145 KB
chardet-3.0.4-py37_1003.conda                174 KB
pysocks-1.7.1-py37_0.tar.bz2                  30 KB
sqlite-3.30.0-h7b6447c_0.tar.bz2             1.9 MB
libprotobuf-3.8.0-h8b12597_0.tar.bz2         4.7 MB
absl-py-0.8.1-py37_0.tar.bz2                 158 KB
libcurl-7.65.3-hda55be3_0.tar.bz2            575 KB
c-ares-1.15.0-h516909a_1001.tar.bz2          100 KB
cffi-1.13.0-py37h2e261b9_0.tar.bz2           224 KB
libedit-3.1.20170329-hf8c457e_1001.tar.bz2     172 KB
cffi-1.13.2-py37h2e261b9_0.tar.bz2           225 KB
yaml-0.1.7-had09818_2.conda                   73 KB
urllib3-1.25.7-py37_0.tar.bz2                165 KB
openssl-1.1.1d-h516909a_0.tar.bz2            2.1 MB
conda-package-handling-1.6.0-py37h7b6447c_0.conda     797 KB
hdf5-1.10.5-nompi_h3c11f04_1104.tar.bz2      3.1 MB
astor-0.7.1-py_0.tar.bz2                      22 KB
pip-19.3.1-py37_0.tar.bz2                    1.9 MB
scipy-1.3.3-py37h921218d_0.tar.bz2          18.0 MB
libedit-3.1.20181209-hc058e9b_0.conda        163 KB
ld_impl_linux-64-2.33.1-h53a641e_7.tar.bz2     653 KB
libffi-3.2.1-hd88cf55_4.conda                 40 KB
gast-0.3.2-py_0.tar.bz2                       11 KB
tqdm-4.40.2-py_0.conda                        53 KB
requests-2.22.0-py37_0.conda                  90 KB
termcolor-1.1.0-py_2.tar.bz2                   6 KB
ncurses-6.1-hf484d3e_1002.tar.bz2            1.3 MB
bzip2-1.0.8-h516909a_2.tar.bz2               396 KB
_libgcc_mutex-0.1-main.tar.bz2                 2 KB
ca-certificates-2019.10.16-0.tar.bz2         131 KB
certifi-2019.9.11-py37_0.tar.bz2             154 KB
keras-applications-1.0.8-py_1.tar.bz2         30 KB
pyopenssl-19.1.0-py37_0.tar.bz2               87 KB
grpcio-1.23.0-py37he9ae1f9_0.tar.bz2         1.1 MB
libblas-3.8.0-14_openblas.tar.bz2             10 KB
idna-2.8-py37_0.conda                         85 KB
conda-4.7.12-py37_0.tar.bz2                  3.0 MB
libstdcxx-ng-9.2.0-hdf63c60_0.tar.bz2        4.5 MB
sqlite-3.30.1-h7b6447c_0.tar.bz2             1.9 MB
libgcc-ng-9.1.0-hdf63c60_0.conda             5.1 MB
ca-certificates-2019.11.27-0.tar.bz2         132 KB
cryptography-2.8-py37h1ba5d50_0.tar.bz2      612 KB
libgfortran-ng-7.3.0-hdf63c60_2.tar.bz2      1.7 MB
pycosat-0.6.3-py37h14c3975_0.conda            79 KB
liblapack-3.8.0-14_openblas.tar.bz2           10 KB
keras-preprocessing-1.1.0-py_0.tar.bz2        33 KB
urllib3-1.24.2-py37_0.conda                  159 KB
python-3.7.4-h265db76_1.conda               32.1 MB
tensorflow-estimator-1.13.0-py_0.tar.bz2     205 KB
tk-8.6.8-hbc83047_0.conda                    2.8 MB
protobuf-3.8.0-py37he1b5a44_2.tar.bz2        679 KB
werkzeug-0.16.0-py_0.tar.bz2                 259 KB
tensorboard-1.13.1-py37_0.tar.bz2            3.3 MB
libgcc-ng-9.2.0-hdf63c60_0.tar.bz2           8.6 MB
conda-4.8.0-py37_1.conda                     2.8 MB
pycparser-2.19-py37_0.conda                  171 KB
libssh2-1.8.2-h22169c7_2.tar.bz2             257 KB
_libgcc_mutex-0.1-main.conda                   3 KB
six-1.12.0-py37_0.conda                       23 KB
wheel-0.33.6-py37_0.tar.bz2                   35 KB
requests-2.22.0-py37_1.tar.bz2                90 KB
tk-8.6.10-hed695b0_0.tar.bz2                 3.2 MB
sqlite-3.30.1-hcee41ef_0.tar.bz2             2.0 MB
libopenblas-0.3.7-h5ec1e0e_5.tar.bz2         7.6 MB

---------------------------------------------------
Total:                                     248.5 MB

Removed xz-5.2.4-h14c3975_1001.tar.bz2
Removed six-1.13.0-py37_0.tar.bz2
Removed krb5-1.16.4-h2fd8d38_0.tar.bz2
Removed zlib-1.2.11-h516909a_1006.tar.bz2
Removed markdown-3.1.1-py_0.tar.bz2
Removed readline-7.0-h7b6447c_5.conda
Removed setuptools-41.4.0-py37_0.tar.bz2
Removed openssl-1.1.1d-h7b6447c_3.tar.bz2
Removed tensorflow-1.13.1-h5ece82f_5.tar.bz2
Removed tensorflow-base-1.13.1-py37h5ece82f_5.tar.bz2
Removed pyopenssl-19.0.0-py37_0.conda
Removed h5py-2.10.0-nompi_py37h513d04c_101.tar.bz2
Removed setuptools-42.0.2-py37_0.tar.bz2
Removed mock-3.0.5-py37_0.tar.bz2
Removed libstdcxx-ng-9.1.0-hdf63c60_0.conda
Removed libffi-3.2.1-he1b5a44_1006.tar.bz2
Removed asn1crypto-1.2.0-py37_0.tar.bz2
Removed ruamel_yaml-0.15.46-py37h14c3975_0.conda
Removed ncurses-6.1-he6710b0_1.conda
Removed readline-8.0-hf8c457e_0.tar.bz2
Removed numpy-1.17.3-py37h95a1406_0.tar.bz2
Removed zlib-1.2.11-h7b6447c_3.conda
Removed python-3.7.3-h357f687_2.tar.bz2
Removed certifi-2019.11.28-py37_0.tar.bz2
Removed xz-5.2.4-h14c3975_4.conda
Removed libcblas-3.8.0-14_openblas.tar.bz2
Removed libpng-1.6.37-hed695b0_0.tar.bz2
Removed tqdm-4.36.1-py_0.conda
Removed ca-certificates-2019.11.28-hecc5488_0.tar.bz2
Removed chardet-3.0.4-py37_1003.conda
Removed pysocks-1.7.1-py37_0.tar.bz2
Removed sqlite-3.30.0-h7b6447c_0.tar.bz2
Removed libprotobuf-3.8.0-h8b12597_0.tar.bz2
Removed absl-py-0.8.1-py37_0.tar.bz2
Removed libcurl-7.65.3-hda55be3_0.tar.bz2
Removed c-ares-1.15.0-h516909a_1001.tar.bz2
Removed cffi-1.13.0-py37h2e261b9_0.tar.bz2
Removed libedit-3.1.20170329-hf8c457e_1001.tar.bz2
Removed cffi-1.13.2-py37h2e261b9_0.tar.bz2
Removed yaml-0.1.7-had09818_2.conda
Removed urllib3-1.25.7-py37_0.tar.bz2
Removed openssl-1.1.1d-h516909a_0.tar.bz2
Removed conda-package-handling-1.6.0-py37h7b6447c_0.conda
Removed hdf5-1.10.5-nompi_h3c11f04_1104.tar.bz2
Removed astor-0.7.1-py_0.tar.bz2
Removed pip-19.3.1-py37_0.tar.bz2
Removed scipy-1.3.3-py37h921218d_0.tar.bz2
Removed libedit-3.1.20181209-hc058e9b_0.conda
Removed ld_impl_linux-64-2.33.1-h53a641e_7.tar.bz2
Removed libffi-3.2.1-hd88cf55_4.conda
Removed gast-0.3.2-py_0.tar.bz2
Removed tqdm-4.40.2-py_0.conda
Removed requests-2.22.0-py37_0.conda
Removed termcolor-1.1.0-py_2.tar.bz2
Removed ncurses-6.1-hf484d3e_1002.tar.bz2
Removed bzip2-1.0.8-h516909a_2.tar.bz2
Removed _libgcc_mutex-0.1-main.tar.bz2
Removed ca-certificates-2019.10.16-0.tar.bz2
Removed certifi-2019.9.11-py37_0.tar.bz2
Removed keras-applications-1.0.8-py_1.tar.bz2
Removed pyopenssl-19.1.0-py37_0.tar.bz2
Removed grpcio-1.23.0-py37he9ae1f9_0.tar.bz2
Removed libblas-3.8.0-14_openblas.tar.bz2
Removed idna-2.8-py37_0.conda
Removed conda-4.7.12-py37_0.tar.bz2
Removed libstdcxx-ng-9.2.0-hdf63c60_0.tar.bz2
Removed sqlite-3.30.1-h7b6447c_0.tar.bz2
Removed libgcc-ng-9.1.0-hdf63c60_0.conda
Removed ca-certificates-2019.11.27-0.tar.bz2
Removed cryptography-2.8-py37h1ba5d50_0.tar.bz2
Removed libgfortran-ng-7.3.0-hdf63c60_2.tar.bz2
Removed pycosat-0.6.3-py37h14c3975_0.conda
Removed liblapack-3.8.0-14_openblas.tar.bz2
Removed keras-preprocessing-1.1.0-py_0.tar.bz2
Removed urllib3-1.24.2-py37_0.conda
Removed python-3.7.4-h265db76_1.conda
Removed tensorflow-estimator-1.13.0-py_0.tar.bz2
Removed tk-8.6.8-hbc83047_0.conda
Removed protobuf-3.8.0-py37he1b5a44_2.tar.bz2
Removed werkzeug-0.16.0-py_0.tar.bz2
Removed tensorboard-1.13.1-py37_0.tar.bz2
Removed libgcc-ng-9.2.0-hdf63c60_0.tar.bz2
Removed conda-4.8.0-py37_1.conda
Removed pycparser-2.19-py37_0.conda
Removed libssh2-1.8.2-h22169c7_2.tar.bz2
Removed _libgcc_mutex-0.1-main.conda
Removed six-1.12.0-py37_0.conda
Removed wheel-0.33.6-py37_0.tar.bz2
Removed requests-2.22.0-py37_1.tar.bz2
Removed tk-8.6.10-hed695b0_0.tar.bz2
Removed sqlite-3.30.1-hcee41ef_0.tar.bz2
Removed libopenblas-0.3.7-h5ec1e0e_5.tar.bz2
WARNING: /home/travis/.conda/pkgs does not exist
Cache location: /home/travis/miniconda/pkgs
Will remove the following packages:
/home/travis/miniconda/pkgs
---------------------------

_libgcc_mutex-0.1-main                         6 KB
certifi-2019.9.11-py37_0                     313 KB
libcblas-3.8.0-14_openblas                    36 KB
tensorflow-1.13.1-h5ece82f_5                  96 KB
conda-4.7.12-py37_0                         11.4 MB
requests-2.22.0-py37_0                       353 KB
six-1.12.0-py37_0                             72 KB
tqdm-4.36.1-py_0                             198 KB
libblas-3.8.0-14_openblas                     36 KB
liblapack-3.8.0-14_openblas                   36 KB
sqlite-3.30.0-h7b6447c_0                     5.1 MB
ca-certificates-2019.10.16-0                 235 KB
cffi-1.13.0-py37h2e261b9_0                   837 KB
pyopenssl-19.0.0-py37_0                      400 KB
setuptools-41.4.0-py37_0                     2.8 MB
urllib3-1.24.2-py37_0                        655 KB

---------------------------------------------------
Total:                                      22.5 MB

removing _libgcc_mutex-0.1-main
removing certifi-2019.9.11-py37_0
removing libcblas-3.8.0-14_openblas
removing tensorflow-1.13.1-h5ece82f_5
removing conda-4.7.12-py37_0
removing requests-2.22.0-py37_0
removing six-1.12.0-py37_0
removing tqdm-4.36.1-py_0
removing libblas-3.8.0-14_openblas
removing liblapack-3.8.0-14_openblas
removing sqlite-3.30.0-h7b6447c_0
removing ca-certificates-2019.10.16-0
removing cffi-1.13.0-py37h2e261b9_0
removing pyopenssl-19.0.0-py37_0
removing setuptools-41.4.0-py37_0
removing urllib3-1.24.2-py37_0
travis_time:end:219b0bdd:start=1576667843379831839,finish=1576667921454993505,duration=78075161666,event=before_install
[0Ktravis_fold:end:before_install.7
[0Ktravis_fold:start:before_install.8
[0Ktravis_time:start:25832136
[0K$ if [[ "${TEST_SPHINX}" == "true" ]]; then pip install "sphinx" "docutils" doctr matplotlib sphinx-math-dollar; fi
travis_time:end:25832136:start=1576667921458678809,finish=1576667921460952093,duration=2273284,event=before_install
[0Ktravis_fold:end:before_install.8
[0Ktravis_fold:start:before_install.9
[0Ktravis_time:start:07f5271a
[0K$ if [[ "${BENCHMARK}" == "true" ]]; then pip install asv; git submodule add https://github.com/sympy/sympy_benchmarks.git; fi
travis_time:end:07f5271a:start=1576667921464206466,finish=1576667921466294259,duration=2087793,event=before_install
[0Ktravis_fold:end:before_install.9
[0Ktravis_fold:start:install.1
[0Ktravis_time:start:165474f9
[0K$ set -e
travis_time:end:165474f9:start=1576667921469448978,finish=1576667921471449856,duration=2000878,event=install
[0Ktravis_fold:end:install.1
[0Ktravis_fold:start:install.2
[0Ktravis_time:start:225ac590
[0K$ if [ "$TRAVIS_PYTHON_VERSION" = "pypy" ]; then virtualenv -p /usr/bin/pypy3 ~/.venv; . ~/.venv/bin/activate; fi
travis_time:end:225ac590:start=1576667921474464437,finish=1576667921476493025,duration=2028588,event=install
[0Ktravis_fold:end:install.2
[0Ktravis_fold:start:install.3
[0Ktravis_time:start:1fb787b4
[0K$ pip install mpmath
Collecting mpmath
[?25l  Downloading https://files.pythonhosted.org/packages/ca/63/3384ebb3b51af9610086b23ea976e6d27d6d97bf140a76a365bd77a3eb32/mpmath-1.1.0.tar.gz (512kB)

[?25hBuilding wheels for collected packages: mpmath
  Building wheel for mpmath (setup.py) ... [?25l- \ done
[?25h  Created wheel for mpmath: filename=mpmath-1.1.0-cp37-none-any.whl size=532240 sha256=06c7e7a15c9ceab39d2f2a9b787ff46645e36beea544d6976e1f47c27ec22252
  Stored in directory: /home/travis/.cache/pip/wheels/63/9d/8e/37c3f6506ed3f152733a699e92d8e0c9f5e5f01dea262f80ad
Successfully built mpmath
Installing collected packages: mpmath
Successfully installed mpmath-1.1.0
travis_time:end:1fb787b4:start=1576667921479808829,finish=1576667922789638286,duration=1309829457,event=install
[0Ktravis_fold:end:install.3
[0Ktravis_fold:start:install.4
[0Ktravis_time:start:0a1e342a
[0K$ if [[ "${TEST_SETUP}" == "true" ]]; then
    # The install cycle below is to test installation on systems without
    # setuptools.
    virtualenv ~/.venv-no-setuptools;
    ~/.venv-no-setuptools/bin/pip install mpmath;
    ~/.venv-no-setuptools/bin/pip uninstall -y setuptools;
    ~/.venv-no-setuptools/bin/python -We:invalid setup.py -q install;
  fi
  python -We:invalid -We::SyntaxWarning -m compileall -f -q sympy/;
  python -We:invalid setup.py -q install;
  pip list --format=columns;
  
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/setuptools/dist.py:476: UserWarning: Normalizing '1.6.dev' to '1.6.dev0'
  normalized_version,
no previously-included directories found matching 'doc/_build'
warning: no files found matching 'TODO'
Package              Version            
-------------------- -------------------
absl-py              0.8.1              
astor                0.7.1              
certifi              2019.11.28         
gast                 0.3.2              
grpcio               1.23.0             
h5py                 2.10.0             
Keras-Applications   1.0.8              
Keras-Preprocessing  1.1.0              
Markdown             3.1.1              
mock                 3.0.5              
mpmath               1.1.0              
numpy                1.17.3             
pip                  19.3.1             
protobuf             3.8.0              
scipy                1.3.3              
setuptools           42.0.2.post20191201
six                  1.13.0             
sympy                1.6.dev0           
tensorboard          1.13.1             
tensorflow           1.13.1             
tensorflow-estimator 1.13.0             
termcolor            1.1.0              
Werkzeug             0.16.0             
wheel                0.33.6             
travis_time:end:0a1e342a:start=1576667922793532331,finish=1576667942596697520,duration=19803165189,event=install
[0Ktravis_fold:end:install.4
[0Ktravis_time:start:08f9d40a
[0K$ set -e
travis_time:end:08f9d40a:start=1576667942600395408,finish=1576667942602518076,duration=2122668,event=script
[0K[32;1mThe command "set -e" exited with 0.[0m
travis_time:start:1611cf18
[0K$ bin/test_travis.sh
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
+[[ -n tensorflow<2 python=3 ]]
+python bin/test_external_imports.py
No unexpected external modules were imported with 'from sympy import *'!
+python bin/test_executable.py
+mkdir empty
+cd empty
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
+[[ true == \t\r\u\e ]]
+cat
+python
Testing optional dependencies
============================= test process starts ==============================
executable:         /home/travis/miniconda/envs/test-environment/bin/python  (3.7.3-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python 
numpy:              1.17.3
random seed:        31138103
hash randomization: on (PYTHONHASHSEED=915001004)

/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:526: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_qint8 = np.dtype([("qint8", np.int8, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:527: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_quint8 = np.dtype([("quint8", np.uint8, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:528: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_qint16 = np.dtype([("qint16", np.int16, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:529: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_quint16 = np.dtype([("quint16", np.uint16, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:530: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_qint32 = np.dtype([("qint32", np.int32, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:535: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  np_resource = np.dtype([("resource", np.ubyte, 1)])
sympy/printing/tests/test_tensorflow.py[9] [0;32m.[0m[0;32m.[0m[0;32m.[0m[0;32m.[0m[0;32m.[0m[0;32m.[0m[0;32m.[0m[0;32m.[0m[0;32m.[0m                        [0;32m[OK][0m

================== tests finished: 9 passed, in 1.09 seconds ===================
============================= test process starts ==============================
executable:         /home/travis/miniconda/envs/test-environment/bin/python  (3.7.3-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python 
numpy:              1.17.3
hash randomization: on (PYTHONHASHSEED=941204357)

/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:526: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_qint8 = np.dtype([("qint8", np.int8, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:527: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_quint8 = np.dtype([("quint8", np.uint8, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:528: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_qint16 = np.dtype([("qint16", np.int16, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:529: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_quint16 = np.dtype([("quint16", np.uint16, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:530: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  _np_qint32 = np.dtype([("qint32", np.int32, 1)])
/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/tensorflow/python/framework/dtypes.py:535: FutureWarning: Passing (type, 1) or '1type' as a synonym of type is deprecated; in a future version of numpy, it will be understood as (type, (1,)) / '(1,)type'.
  np_resource = np.dtype([("resource", np.ubyte, 1)])

================== tests finished: 0 passed, in 0.65 seconds ===================
+[[ tensorflow<2 python=3 == *\m\a\t\p\l\o\t\l\i\b* ]]
+[[ tensorflow<2 python=3 == *\s\y\m\e\n\g\i\n\e* ]]
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
+[[ '' == \t\r\u\e ]]
travis_time:end:1611cf18:start=1576667942605661270,finish=1576667946006817161,duration=3401155891,event=script
[0K[32;1mThe command "bin/test_travis.sh" exited with 0.[0m
travis_time:start:079fc4c7
[0K$ if [[ "${TEST_SPHINX}" == "true" ]]; then doctr deploy dev --deploy-repo sympy/sympy_doc --command './generate_indexes.py'; fi
travis_time:end:079fc4c7:start=1576667946010483833,finish=1576667946012719686,duration=2235853,event=script
[0K[32;1mThe command "if [[ "${TEST_SPHINX}" == "true" ]]; then doctr deploy dev --deploy-repo sympy/sympy_doc --command './generate_indexes.py'; fi" exited with 0.[0m
travis_time:start:2da3fd3c
[0K$ if [[ "${TEST_COVERAGE}" == "true" ]]; then bash <(curl -s https://codecov.io/bash) || echo "Codecov did not collect coverage reports"; fi
travis_time:end:2da3fd3c:start=1576667946015798847,finish=1576667946017894471,duration=2095624,event=script
[0K[32;1mThe command "if [[ "${TEST_COVERAGE}" == "true" ]]; then bash <(curl -s https://codecov.io/bash) || echo "Codecov did not collect coverage reports"; fi" exited with 0.[0m
travis_time:start:26bbcc1e
[0K$ if [[ "${BENCHMARK}" == "true" ]]; then asv machine --yes --config asv.conf.travis.json; asv run --config asv.conf.travis.json; asv compare master HEAD --config asv.conf.travis.json --factor 1.5; fi
travis_time:end:26bbcc1e:start=1576667946020895009,finish=1576667946022990581,duration=2095572,event=script
[0K[32;1mThe command "if [[ "${BENCHMARK}" == "true" ]]; then asv machine --yes --config asv.conf.travis.json; asv run --config asv.conf.travis.json; asv compare master HEAD --config asv.conf.travis.json --factor 1.5; fi" exited with 0.[0m


Done. Your build exited with 0.

```
</p>
</details>
