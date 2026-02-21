#!/usr/bin/python3

#   groupbutton.py
#
#	Copyright 2010 Matias Sars
#   Copyright (C) 2015-2019 Gooroom <gooroom@gooroom.kr>
#
#	DockbarX is free software: you can redistribute it and/or modify
#	it under the terms of the GNU General Public License as published by
#	the Free Software Foundation, either version 3 of the License, or
#	(at your option) any later version.
#
#	DockbarX is distributed in the hope that it will be useful,
#	but WITHOUT ANY WARRANTY; without even the implied warranty of
#	MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#	GNU General Public License for more details.
#
#	You should have received a copy of the GNU General Public License
#	along with dockbar.  If not, see <http://www.gnu.org/licenses/>.

from setuptools._distutils.core import setup

VERSION = "0.92"

data_files=[
            ("/usr/bin", ["dockbarx_factory", "dbx_preference", "dockx"]),
            ("/usr/lib/bonobo/servers", ["GNOME_DockBarXApplet.server"]),
            ("/usr/share/applications/", ["dbx_preference.desktop"]),
            ("/usr/share/applications/", ["DockX.desktop"]),
            ("/etc/xdg/autostart/", ["zeitgeist-daemon.desktop"]),
            ("/usr/share/glib-2.0/schemas", ["org.dockbarx.gschema.xml"]),
         ]

setup(name="Dockbarx",
      version=VERSION,
      description="A dock-ish gnome-applet",
      author="Aleksey Shaferov and Matias Sars",
      url="http://launchpad.net/dockbar/",
      packages=["dockbarx"],
      data_files=data_files,
     )
