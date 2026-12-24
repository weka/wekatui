#!/usr/bin/env python
from setuptools import setup

setup(
	name="wekatui",
	version="0.1.4",
	description="A library for creating simple text-based data input screens",
	author="Vince Fleming",
	author_email="vince@weka.io",
	url="http://github.com/weka/wekatui/",
	packages=['wekatui', 'wekatui.compatibility_code'],
	license='New BSD License',
	classifiers= [
	    'Development Status :: 5 - Production/Stable',
	    'Programming Language :: Python :: 3',
	    'Programming Language :: Python :: 2.6',
	    'Programming Language :: Python :: 2.7',
	    'Environment :: Console',
	    'Operating System :: POSIX',
	    'Environment :: Console :: Curses',
	    'Intended Audience :: Developers',
	    'License :: OSI Approved :: BSD License',
	    'Topic :: Terminals'
	    ],
	long_description = """This library provides a framework for developing console applications using Python and curses.
Most of the code was shamelessly stolen from npyscreen (https://github.com/npcole/npyscreen), which appears to be a dead project, as the author (Nicholas Cole) has been unresponsive and has not made any changes in years.
However, the base code was useful for our purposes, and will retain the copyright info in the files.
"""
)
