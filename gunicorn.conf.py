# -*- coding: utf-8 -*-

import multiprocessing as mp
import os

# Server socket
bind = '{server}:{port}'.format(server=os.environ['SERVER_IP'],
                                port=os.environ['SERVER_PORT'])
# Workers num
workers = (mp.cpu_count() * 2) + 1
