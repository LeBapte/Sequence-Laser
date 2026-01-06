# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 13:38:27 2025

@author: bapti
"""
import os
import sys

# Définir les variables d'environnement requises
os.environ['PYTHONPATH'] = '/opt/muquans/python'
os.environ['PATH'] = '/opt/muquans/bin:' + os.environ.get('PATH', '')
os.environ['PYTHON_DLLX_PATH'] = '/opt/muquans/bin/modules/'

# Ajouter manuellement PYTHONPATH au sys.path pour les imports Python
sys.path.insert(0, '/opt/muquans/python')

import math
import smiseq_remote
import numpy as np

rpi_seq='10.0.3.103'


# DDS channels for seq.dds

DDS_RF1=0
DDS_SLAVE=1
DDS_AOM_3DMOT=2
DDS_AOM_2DMOT=3
# on AUX_DDSQ
DDS_OMEGA1=4


seq = smiseq_remote.Smiseq(rpi_seq + ':1889')
dds_rtts = seq.rtts(server=rpi_seq + ':3000', trig='arm_timer')
dds = seq.dds(dds_rtts, bench_type='ixatom')



while True:
    
    ## 0-Initialisation 10us
    
    seq.set_discrete('SWITCH_RF1', 0, 0)
    seq.set_discrete('SWITCH_OMEGA1', 0, 0)
    seq.set_discrete('SWITCH_AOM_3DMOT', 0, 0)
    seq.set_discrete('SWITCH_AOM_2DMOT', 0, 0)
    
    dds.quad_set_freq(DDS_SLAVE, 68.125e6)
    dds.quad_set_freq(DDS_OMEGA1, 62.5e6)
    dds.quad_set_freq(DDS_RF1, 158e6)
    dds.quad_set_freq(DDS_AOM_3DMOT, 80e6)
    dds.quad_set_freq(DDS_AOM_2DMOT, 80e6)  
    dds.commit(0, internal_update=False)
    
    ## 1-MOT LOADING 4000ms
    
    seq.ao_set('Vr_AOM_3DMOT', 10e-6, 5)
    seq.ao_set('Vr_AOM_2DMOT', 10e-6, 5)
    seq.ao_set('OMEGA1_Atten_1GHz', 10e-6, 5)
    seq.ao_set('OMEGA1_Atten_1GHz', 10e-6, 1)
    
    ## 2-Transfert 80ms

    #ramps

    seq.set_discrete('SWITCH_AOM_2DMOT', 4080.01e-3, 1)
    
    ## 3-CMOT 10ms

    seq.ao_set('OMEGA1_Atten_1GHz', 4090.01e-3, 4.1) #etudier valeur

    ## 4-CMOT 5.5ms

    #ramps

    seq.set_discrete('SWITCH_AOM_3DMOT', 4095.51e-3, 1)

    ## 5-Pompage 0.5ms

    dds.quad_set_freq(DDS_OMEGA1, 62.5e6)
    dds.quad_set_freq(DDS_RF1, 158e6)
    dds.commit(4096.01e-3, internal_update=False)

    ## 6-Imagerie 1 

    seq.set_discrete('SWITCH_AOM_3DMOT', 8140.41e-3, 0)
    seq.set_discrete('SWITCH_AOM_3DMOT', 8140.51e-3, 1)

    ## 7-Imagerie 2

    seq.set_discrete('SWITCH_AOM_3DMOT', 8241.01e-3, 0)
    seq.set_discrete('SWITCH_AOM_3DMOT', 8241.11e-3, 1)

    seq.cycle_end()
    seq.commit()