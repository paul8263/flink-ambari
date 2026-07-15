# -*- coding: utf-8 -*-
"""
Licensed to the Apache Software Foundation (ASF) under one or more
contributor license agreements.  See the NOTICE file distributed with
    this work for additional information regarding copyright ownership.
The ASF licenses this file to You under the Apache License, Version 2.0
(the "License"); you may not use this file except in compliance with
    the License.  You may obtain a copy of the License at
http://www.apache.org/licenses/LICENSE-2.0
Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
"""

# from resource_management.libraries.functions.version import format_hdp_stack_version, compare_versions
# from resource_management.core.logger import Logger
from resource_management import *
import commands
import os
import repoin

config = Script.get_config()

# env settings

FLINK_TAR_NAME = 'flink.tar.gz'
STACK_VERSION = '3.0.1.0-187'
# Flink dir name inside flink tarball
FLINK_DIR_NAME = 'flink-2.1.3'
JDK_DIR_NAME = 'jdk-17.0.19+10'


flink_user = 'flink'
flink_group = 'flink'

AUX_ENABLED = True
flink_base_download_url_from_aux = commands.getoutput('cat /etc/yum.repos.d/aux.repo | grep "baseurl" | head -1 | awk -F= \'{print $2"/flink2/"}\'')

if AUX_ENABLED:
    flink_download_url = os.path.join(flink_base_download_url_from_aux, FLINK_TAR_NAME)
else:
    flink_download_url = os.path.join(repoin.get_base_url(), 'flink2', FLINK_TAR_NAME)

stack_root = Script.get_stack_root()
flink_installation_dir = os.path.join(stack_root, STACK_VERSION, 'flink2')
FLINK_HOME = os.path.join(flink_installation_dir, FLINK_DIR_NAME)

# JDK
jdk_tar_name_arm = 'OpenJDK17U-jdk_aarch64_linux_hotspot_17.0.19_10.tar.gz'
jdk_tar_name_x86 = 'OpenJDK17U-jdk_x64_linux_hotspot_17.0.19_10.tar.gz'
if AUX_ENABLED:
    jdk_download_url_arm = os.path.join(flink_base_download_url_from_aux, 'jdk', jdk_tar_name_arm)
    jdk_download_url_x86 = os.path.join(flink_base_download_url_from_aux, 'jdk', jdk_tar_name_x86)
else:
    jdk_download_url_arm = os.path.join(repoin.get_base_url(), 'flink2', 'jdk', jdk_tar_name_arm)
    jdk_download_url_x86 = os.path.join(repoin.get_base_url(), 'flink2', 'jdk', jdk_tar_name_x86)
jdk_installation_dir = os.path.join(stack_root, STACK_VERSION, 'flink2')
JAVA_HOME = os.path.join(jdk_installation_dir, JDK_DIR_NAME)

# config.yaml
flink_conf = config['configurations']['flink2-conf']['content']

# log4j.properties
log4j_props = config['configurations']['flink2-log4j']['content']

# log4j-cli.properties
log4j_cli_props = config['configurations']['flink2-log4j-cli']['content']

# log4j-console.properties
log4j_console_props = config['configurations']['flink2-log4j-console']['content']

# log4j-session.properties
log4j_session_props = config['configurations']['flink2-log4j-session']['content']

# standalone

standalone_enabled = False
