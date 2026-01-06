# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 13:37:35 2025

@author: bapti
"""

import os
import sys

import ctypes as ct
import dllx

dso = dllx.CDLL('smiseq_remote')
                                                      
dso.smiseq_remote_peer_instantiate.restype = ct.c_void_p
dso.smiseq_remote_peer_instantiate.argtypes = [ ct.c_char_p, ct.c_char_p ]

dso.smiseq_remote_watchdog_peer_add.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_uint ]

dso.smiseq_remote_cycle_begin.argtypes = [ ct.c_void_p, ct.c_double, ct.c_bool ]
dso.smiseq_remote_cycle_end.argtypes = [ ct.c_void_p ]
dso.smiseq_remote_set_discrete.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_double, ct.c_int ]
dso.smiseq_remote_toggle_discrete.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_double ]
dso.smiseq_remote_ao_set.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_double, ct.c_double ]
dso.smiseq_remote_ao_ramp.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_double, ct.c_double, ct.c_double, ct.c_double, ct.c_size_t ]
  
dso.smiseq_remote_trig_vc.argtypes = [ ct.c_void_p, ct.c_double ]
dso.smiseq_remote_signal_dma_interrupt.argtypes = [ ct.c_void_p, ct.c_double ]
dso.smiseq_remote_signal_arm_timer_interrupt.argtypes = [ ct.c_void_p, ct.c_double ]
dso.smiseq_remote_async_set_discrete.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_int ]
dso.smiseq_remote_async_ao_set.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_double ]

dso.smiseq_remote_commit.argtypes = [ ct.c_void_p ]


class Smiseq:
  def __init__(self, server, trig_edges_sync=None):
    self.handle = dso.smiseq_remote_peer_instantiate(server.encode(), trig_edges_sync.encode() if trig_edges_sync else None)
    
  def add_watchdog(self, peer):
    dso.smiseq_remote_watchdog_peer_add(self.handle, peer.encode(), int.from_bytes(os.urandom(4), sys.byteorder))

  def cycle_begin(self, duration, triggered=False):
    dso.smiseq_remote_cycle_begin(self.handle, duration, triggered)
    
  def cycle_end(self):
    dso.smiseq_remote_cycle_end(self.handle)
    
  def set_discrete(self, name, t, val):
    dso.smiseq_remote_set_discrete(self.handle, name.encode(), t, val)
    
  def toggle_discrete(self, name, t):
    dso.smiseq_remote_toggle_discrete(self.handle, name.encode(), t)
    
  def ao_set(self, name, t, val):
    dso.smiseq_remote_ao_set(self.handle, name.encode(), t, val)
                      
  def ao_ramp(self, name, t, v0, v1, duration, npoints=30):
    dso.smiseq_remote_ao_ramp(self.handle, name.encode(), t, v0, v1, duration, npoints)
    
  def trig_vc(self, t):
    dso.smiseq_remote_trig_vc(self.handle, t)

  def signal_dma_interrupt(self, t):
    dso.smiseq_remote_signal_dma_interrupt(self.handle, t)

  def signal_dma_interrupt(self, t):
    dso.smiseq_remote_signal_dma_interrupt(self.handle, t)
    
  def async_set_discrete(self, name, val):
    dso.smiseq_remote_async_set_discrete(self.handle, name.encode(), val)
    
  def async_ao_set(self, name, val):
    dso.smiseq_remote_async_ao_set(self.handle, name.encode(), val)

  def commit(self, wait=True):
    dso.smiseq_remote_commit(self.handle, wait)
    
  def rtts(self, server, trig=None, use_edges_sync=False, explicit_reset=False):
    return SmiseqRTTS(self.handle, server, trig, use_edges_sync, explicit_reset)
    
  def dds(self, rtts, bench_type=None):
    return SmiseqDDS(self.handle, rtts.handle, bench_type)
  
  def acq(self, rtts):
    return SmiseqAcq(rtts.handle)



                                                  
                                                  
dso.smiseq_remote_rtts_session_instantiate.restype = ct.c_void_p
dso.smiseq_remote_rtts_session_instantiate.argtypes = [ ct.c_void_p, ct.c_char_p, ct.c_char_p, ct.c_bool ]


# internal testing
dso.smiseq_remote_rtts_session_add_event_gpio.restype = ct.c_void_p
dso.smiseq_remote_rtts_session_add_event_gpio.argtypes = [ ct.c_void_p, ct.c_int, ct.c_int ]

# internal testing
dso.smiseq_remote_rtts_session_commit_group.restype = ct.c_void_p
dso.smiseq_remote_rtts_session_commit_group.argtypes = [ ct.c_void_p, ct.c_double ]
                                          
dso.smiseq_remote_rtts_session_trig.argtypes = [ ct.c_void_p ]
    
class SmiseqRTTS:
  def __init__(self, smiseq_handle, server, trig, use_edges_sync, explicit_reset):
    self.handle = dso.smiseq_remote_rtts_session_instantiate(smiseq_handle, server.encode(), trig.encode() if trig else None, use_edges_sync, explicit_reset)
    
  def gpio_set(self, gpio, val):
    dso.smiseq_remote_rtts_session_add_event_gpio(self.handle, gpio, val)
    
  def commit(self, t):
    dso.smiseq_remote_rtts_session_commit_group(self.handle, t)

  def trig(self):
    dso.smiseq_remote_rtts_session_trig(self.handle)



dso.smiseq_remote_rtseq_instantiate.restype = ct.c_void_p
dso.smiseq_remote_rtseq_instantiate.argtypes = [ ct.c_void_p, ct.c_void_p, ct.c_char_p ]

dso.smiseq_remote_rtseq_set_discrete_ddsq_update.argtypes = [ ct.c_void_p, ct.c_char_p ]
dso.smiseq_remote_rtseq_set_discrete_dds48_update.argtypes = [ ct.c_void_p, ct.c_char_p ]
               
dso.smiseq_remote_rtseq_quad_set_freq.argtypes = [ ct.c_void_p, ct.c_bool, ct.c_int, ct.c_double ]
dso.smiseq_remote_rtseq_quad_set_phase.argtypes = [ ct.c_void_p, ct.c_int, ct.c_double ]
dso.smiseq_remote_rtseq_quad_set_freq_phase.argtypes = [ ct.c_void_p, ct.c_int, ct.c_double, ct.c_double ]


dso.smiseq_remote_rtseq_quad_sweep.argtypes = [ ct.c_void_p, ct.c_int, ct.c_double, ct.c_double, ct.c_double ]
dso.smiseq_remote_rtseq_quad_sweep_to.argtypes = [ ct.c_void_p, ct.c_int, ct.c_double, ct.c_double ]

dso.smiseq_remote_rtseq_quad_enable_amplitude_multiplier.argtypes = [ ct.c_void_p, ct.c_int, ct.c_uint ]
dso.smiseq_remote_rtseq_quad_disable_amplitude_multiplier.argtypes = [ ct.c_void_p, ct.c_int ]

dso.smiseq_remote_rtseq_quad_RU_RD_prologue.restype = None
dso.smiseq_remote_rtseq_quad_RU_RD_prologue.argtypes = [ ct.c_void_p ]

dso.smiseq_remote_rtseq_quad_RU_RD_epilogue.restype = None
dso.smiseq_remote_rtseq_quad_RU_RD_epilogue.argtypes = [ ct.c_void_p, ct.c_int, ct.c_int, ct.c_int, ct.c_int ]



dso.smiseq_remote_rtseq_raman_set_freq.argtypes = [ ct.c_void_p, ct.c_double ]
dso.smiseq_remote_rtseq_raman_set_phase.argtypes = [ ct.c_void_p, ct.c_double ]
dso.smiseq_remote_rtseq_raman_set_freq_phase.argtypes = [ ct.c_void_p, ct.c_double, ct.c_double ]
dso.smiseq_remote_rtseq_raman_clear_chirp.argtypes = [ ct.c_void_p ]
dso.smiseq_remote_rtseq_raman_minimize_chirp_error.argtypes = [ ct.c_bool ]
dso.smiseq_remote_rtseq_raman_set_chirp.restype = ct.c_double
dso.smiseq_remote_rtseq_raman_set_chirp.argtypes = [ ct.c_void_p, ct.c_bool, ct.c_double, ct.c_double, ct.c_double, ct.c_double ]
dso.smiseq_remote_rtseq_raman_adjust_phase_in_chirp_mode.argtypes = [ ct.c_void_p, ct.c_double ]

dso.smiseq_remote_rtseq_commit.argtypes = [ ct.c_void_p, ct.c_double, ct.c_bool, ct.c_double, ct.c_char_p ]
dso.smiseq_remote_rtseq_async_commit.argtypes = [ ct.c_void_p, ct.c_bool ]

class SmiseqDDS:
  def __init__(self, smiseq_handle, rtts_handle, bench_type):
    self.handle = dso.smiseq_remote_rtseq_instantiate(smiseq_handle, rtts_handle, bench_type.encode())
    
  def set_discrete_ddsq_update(self, name):
    dso.smiseq_remote_rtseq_set_discrete_ddsq_update(self.handle, name.encode())
    
  def set_discrete_dds48_update(self, name):
    dso.smiseq_remote_rtseq_set_discrete_dds48_update(self.handle, name.encode())
    
  def quad_set_freq(self, channel, f, raw=False):
    dso.smiseq_remote_rtseq_quad_set_freq(self.handle, raw, channel, f)

  def quad_set_phase(self, channel, rad):
    dso.smiseq_remote_rtseq_quad_set_phase(self.handle, channel, rad)
    
  def quad_set_freq_phase(self, channel, f, rad):
    dso.smiseq_remote_rtseq_quad_set_freq_phase(self.handle, channel, f, rad)
    
  def quad_sweep(self, channel, fstart, fend, duration):
    dso.smiseq_remote_rtseq_quad_sweep(self.handle, channel, fstart, fend, duration)    

  def quad_sweep_to(self, channel, fto, duration):
    dso.smiseq_remote_rtseq_quad_sweep_to(self.handle, channel, fto, duration)
    
  def quad_enable_amplitude_multiplier(self, channel, multiplier):
    dso.smiseq_remote_rtseq_quad_enable_amplitude_multiplier(self.handle, channel, multiplier)
    
  def quad_disable_amplitude_multiplier(self, channel):
    dso.smiseq_remote_rtseq_quad_disable_amplitude_multiplier(self.handle, channel)

  def quad_RU_RD_prologue(self):
    dso.smiseq_remote_rtseq_quad_RU_RD_prologue(self.handle)
 
  def quad_RU_RD_epilogue(self, channelA=-1, channelA_amp=0, channelB=-1, channelB_amp=0):
    dso.smiseq_remote_rtseq_quad_RU_RD_epilogue(self.handle, channelA, channelA_amp, channelB, channelB_amp)

  def raman_set_freq(self, f):
    dso.smiseq_remote_rtseq_raman_set_freq(self.handle, f)
    
  def raman_set_phase(self, rad):
    dso.smiseq_remote_rtseq_raman_set_phase(self.handle, rad)
    
  def raman_set_freq_phase(self, f, rad):
    dso.smiseq_remote_rtseq_raman_set_freq_phase(self.handle, f, rad)
 
  def raman_clear_chirp(self):
    dso.smiseq_remote_rtseq_raman_clear_chirp(self.handle)

  def raman_minimize_chirp_error(self, onoff=True):
    dso.smiseq_remote_rtseq_raman_minimize_chirp_error(onoff)

  def raman_set_chirp(self, fstart, phase, stepduration, alpha, pre_clear=True):
    return dso.smiseq_remote_rtseq_raman_set_chirp(self.handle, pre_clear, fstart, phase, stepduration, alpha)

  def raman_adjust_phase_in_chirp_mode(self, rad):
    dso.smiseq_remote_rtseq_raman_adjust_phase_in_chirp_mode(self.handle, rad)
   
  def commit(self, t, internal_update=True, margin=0, tag=None):
    dso.smiseq_remote_rtseq_commit(self.handle, t, internal_update, margin, tag.encode() if tag else None)

  def async_commit(self, flush=True):
    dso.smiseq_remote_rtseq_async_commit(self.handle, flush)


dso.smiseq_remote_acq_instantiate.restype = ct.c_void_p
dso.smiseq_remote_acq_instantiate.argtypes = [ ct.c_void_p ]

dso.smiseq_remote_acq_burst_instantiate.restype = ct.c_void_p
dso.smiseq_remote_acq_burst_instantiate.argtypes = [ ct.c_void_p, ct.c_double, ct.c_uint, ct.c_double, (ct.c_double*2)*4 ]

dso.smiseq_remote_acq_burst_get_prologue.argtypes = [ ct.c_void_p, ct.POINTER(ct.c_uint), ct.POINTER(ct.c_uint) ]
                       
dso.smiseq_remote_acq_burst_free.argtypes = [ ct.c_void_p ]

class SmiseqAcqBurst:
  def __init__(self, acq_handle, t, id, duration, win):
    self.handle = dso.smiseq_remote_acq_burst_instantiate(acq_handle, t, id, duration, win)

  def get(self):
    
    if not self.handle:
      return []
    
    n_channel = ct.c_uint()
    n_win = ct.c_uint()
    dso.smiseq_remote_acq_burst_get_prologue(self.handle, ct.byref(n_channel), ct.byref(n_win))
    
    ct_X = (ct.c_double * n_channel.value) * n_win.value
    dso.smiseq_remote_acq_burst_get.argtypes = [ ct.c_void_p, ct_X ]
    
    ct_x = ct_X()
    dso.smiseq_remote_acq_burst_get(self.handle, ct_x)
    
    x = []
    for i in range(len(ct_x)):
      x.append(list(ct_x[i]))
      
    return x
    
  def __del__(self):
    dso.smiseq_remote_acq_burst_free(self.handle)

                         
class SmiseqAcq:
  def __init__(self, rtts_handle):
    self.handle = dso.smiseq_remote_acq_instantiate(rtts_handle)

  def prepare_ct_win(self, duration, win):
    ct_win = ((ct.c_double*2)*4)()
    
    if win:
      
      if isinstance(win, str) and win.casefold() == 'all':
        
        ct_win[0][1] = duration
        
      elif isinstance(win, list):
        
        for i in range(len(win)):
          for j in range(len(win[i])):
            ct_win[i][j] = win[i][j]
            
    return ct_win

  def burst(self, t, id, duration, win=None):
    return SmiseqAcqBurst(self.handle, t, id, duration, self.prepare_ct_win(duration, win))
