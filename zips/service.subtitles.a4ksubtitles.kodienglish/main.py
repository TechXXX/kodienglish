# -*- coding: utf-8 -*-

import sys
import os
import importlib

if __name__ == '__main__':
    os.environ.pop('A4KSUBTITLES_API_MODE', '')
    core = importlib.import_module('a4kSubtitles.core')
    core.main(int(sys.argv[1]), sys.argv[2][1:])
