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
  
  # begin composition of cycle for both seqs
  # cycle duration can be explicitly set or using zero means use implicit duration
  # (cycle stops after last scheduled op)
  # cycle start for both seq is triggered by an external discrete rising edge
  
  # 200 ms explicit cycle duration
  seq.cycle_begin(200e-3, triggered=True)
  
  
  # discretes:
  # SWITCH_OMEGA2
  # SWITCH_AOM_3DMOT
  # SWITCH_AOM_2DMOT
  # SWITCH_RF1
  # SWITCH_RF2 smi 17 high
  # SWITCH_OMEGA1 smi 25 low
  
  # AOs:
  # Vr_AOM_2DMOT
  # Vr_RF1
  # Vr_AOM_3DMOT
  # Vr_RF2
  # OMEGA1_Atten_1GHz
  # OMEGA2_Atten_8GHz
  
  # set SWITCH_AOM_3DMOT blocking
  seq.set_discrete('SWITCH_AOM_3DMOT', 5e-3, 1)
  
  
  # set AOM_2DMOT a AOM_3DMOT atten (setpoint in volts) at start
  seq.ao_set('Vr_AOM_2DMOT', 0., 5)
  seq.ao_set('Vr_AOM_3DMOT', 0., 1.2)
  
  # make a 10 us pulse on AOM_2DMOT at 100 ms
  seq.set_discrete('SWITCH_AOM_2DMOT', .1, 0)
  seq.set_discrete('SWITCH_AOM_2DMOT', .1+10e6, 1)
  
  # # open AOM_3DMOT switch
  # seq.set_discrete('SWITCH_AOM_3DMOT', .11, 0)
  # # make a ramp on AOM_3DMOT @ 110 ms : from 1.2V to 0.4V in 500 us
  # seq.ao_ramp('Vr_AOM_3DMOT', .11, 1.2, .4, 500e-6)

  
  # 
  # various DDS commands
  #
  # internal_update meaning in dds.commit :
  #
  # True : DDS prog is done at specified time and DDS registers update
  #         is done at end of prog (several tenths is after time with us jitter)
  #
  # False : DDS prog is done before specified time in order DDS registers update
  #         is done precisely at time (ns jitter)
  #
  
  
  # # single tone on DDS channels @ 50 ms with internal_update
  # dds.quad_set_freq(DDS_SLAVE, 100e6)
  # dds.quad_set_freq(DDS_RF1, 100e6)
  # dds.commit(50e-3, internal_update=True)
  
  # # single tone & ramp on DDS channels @ 51e-3 without internal_update
  # dds.quad_set_freq(DDS_RF1, 95e6)
  # # ramp duration 1 ms
  # dds.quad_sweep_to(DDS_SLAVE, 110e6, 1e-3);
  # dds.commit(51e-3, internal_update=False)
  
  # # dds raman RF2 -- single tone @ 100 ms
  # dds.raman_set_freq(65e6)
  # dds.commit(100e-3, internal_update=False)
  
  # # dds raman RF2 -- chirp @ 150 ms
  # dds.raman_set_chirp(fstart=80e6, phase=math.pi/2, stepduration=1e-6, alpha=25e6)
  # dds.commit(150e-3, internal_update=False)
  
  seq.cycle_end()
  seq.commit()
