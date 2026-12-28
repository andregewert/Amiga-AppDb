#!/usr/bin/env python3
# mkdist.py - builds the Aminet archive AppDb.lha from the built tree
#
# Copyright (c) 2026 André Gewert <agewert@ubergeek.de>, MIT License
#
# Creates dist/AppDb/ with the programs, their catalogs and desktop files, the
# installer, the manual (bin/AppDb.guide), the drawer Developer with the public
# interface, the sources, which build without git, and icons: Modern Icons next
# to the files and a complete set of every style in Icons/<Style>/. Then packs
# it with lha. The common parts come from amiga-devkit/tools/distlib.py.
# Run "make dist".

import os, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import ROOT, WBDRAWER, WBTOOL, WBPROJECT  # noqa: E402  (registers the motifs)
from distlib import copy, copytree, copy_devkit, package_icons, pack  # noqa: E402

NAME = 'AppDb'
DRAWER_ICON = NAME + '-Drawer'      # Icons/<Style>/: icon of the package drawer
DIST = os.path.join(ROOT, 'dist')
PKG = os.path.join(DIST, NAME)
PROGRAMS = ('AppDb', 'AppDbEditor', 'AppRun', 'AppScan')
# Developer/: what other programs need, file in the repository
DEVELOPER = (('C', ('include/appdb.h', 'include/applist.h', 'include/appdb_rexx.h', 'client/appdb_client.c')),
             ('Examples', ('client/example/AppList.c', 'client/example/AppMenu.rexx')))
GUIDES = ('AppDb-API.guide', 'DesktopEntries.guide')        # make guide, file in build/
SOURCES = ('appscan', 'catalogs', 'client', 'common', 'docs', 'editor', 'examples', 'include', 'package',
           'shell', 'src', 'test', 'tools')


def main():
    b = lambda *p: os.path.join(ROOT, *p)
    shutil.rmtree(DIST, ignore_errors=True)
    os.makedirs(PKG)

    for name in PROGRAMS:
        copy(b('bin', name), os.path.join(PKG, name))
    copy(b('appscan', 'KnownPrograms'), os.path.join(PKG, 'KnownPrograms'))
    # not all of bin/: it may hold files of a test on the Amiga
    languages = sorted(f[:-3] for f in os.listdir(b('catalogs')) if f.endswith('.ct'))
    for lang in languages:
        for name in PROGRAMS:
            copy(b('bin', 'Catalogs', lang, name + '.catalog'),
                 os.path.join(PKG, 'Catalogs', lang, name + '.catalog'))
    for d in (b('examples'), b('editor')):
        for f in sorted(os.listdir(d)):
            if f.endswith('.desktop'):
                copy(os.path.join(d, f), os.path.join(PKG, 'Applications', f))
    copy(b('package', NAME + '.readme'), os.path.join(PKG, NAME + '.readme'))
    copy(b('package', 'Install'), os.path.join(PKG, 'Install'))
    # starts AppDb from WBStartup
    copy(b('package', 'Startup'), os.path.join(PKG, 'Startup', NAME))
    copy(b('LICENSE'), os.path.join(PKG, 'LICENSE'))
    copy(b('bin', 'AppDb.guide'), os.path.join(PKG, 'AppDb.guide'))

    for name in GUIDES:
        copy(b('build', name), os.path.join(PKG, 'Developer', name))
    copy(b('bin', 'AppList'), os.path.join(PKG, 'Developer', 'Examples', 'AppList'))
    for d, files in DEVELOPER:
        for f in files:
            copy(b(f), os.path.join(PKG, 'Developer', d, os.path.basename(f)))

    # sources in the layout of the repository, so "make" works there
    src = os.path.join(PKG, 'Source')
    for d in SOURCES:
        copytree(b(d), os.path.join(src, d), ignore=('__pycache__',))
    for f in ('Makefile', 'README.md', 'README.de.md', 'CLAUDE.md', 'LICENSE'):
        copy(b(f), os.path.join(src, f))
    copy_devkit(os.path.join(src, 'amiga-devkit'))

    mv = dict(default_tool='SYS:Utilities/MultiView')
    icons = [('Install', 'install', WBPROJECT,
              dict(default_tool='Installer', tooltypes=('APPNAME=AppDb', 'MINUSER=AVERAGE'))),
             # DONOTWAIT: in WBStartup the Workbench must not wait for its end
             ('AppDb', 'appdb', WBTOOL, dict(stack=16384, tooltypes=('DONOTWAIT',))),
             ('Startup/AppDb', 'appdb', WBPROJECT,
              dict(default_tool='C:AppDb', stack=16384, tooltypes=('DONOTWAIT',))),
             ('AppDbEditor', 'editor', WBTOOL, dict(stack=32768)),
             (NAME + '.readme', 'readme', WBPROJECT, mv),
             ('LICENSE', 'license', WBPROJECT, mv),
             ('AppDb.guide', 'readme', WBPROJECT, mv)]
    icons += [('Developer/' + name, 'readme', WBPROJECT, mv) for name in GUIDES]
    icons += [('Developer/%s/%s' % (d, os.path.basename(f)), 'readme', WBPROJECT, mv)
              for d, files in DEVELOPER for f in files]
    for d in ['Applications', 'Catalogs', 'Developer', 'Developer/C', 'Developer/Examples', 'Icons',
              'Source'] + ['Catalogs/' + l for l in languages]:
        icons.append((d, 'drawer', WBDRAWER, {}))
    # the drawer is called like the program, whose icon is AppDb.info
    package_icons(PKG, NAME, icons, DRAWER_ICON)

    pack(DIST, NAME)


if __name__ == '__main__':
    main()
