#!/usr/bin/env python
# encoding: utf-8

import sys
import os
import wekatui

import inspect
import wekatui
from wekatui.widget import Widget

def main(*args):
    members = inspect.getmembers(wekatui)
    for m in members:
        name, cl = m
        if isinstance(m, wekatui.Form):
            print "True"
        


if __name__ == '__main__':
    main()
    #wekatui.wrapper(main)

