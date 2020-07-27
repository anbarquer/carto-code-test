# -*- coding: utf-8 -*-

import os

DEPLOY_PATH = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))

# Project paths
PATHS = {
    'deploy': os.path.join(DEPLOY_PATH, 'deploy.yaml')
}
