import os
import ctypes as ct

path=None


raise_error_errno_value = -559030611 # 0xdeaddead

class CDLL(ct.CDLL):
  
  class _FuncPtr(ct._CFuncPtr):

    if os.name == 'posix':
      _flags_ = ct._FUNCFLAG_CDECL | ct._FUNCFLAG_USE_ERRNO
    else:
      _flags_ = ct._FUNCFLAG_CDECL | ct._FUNCFLAG_USE_LASTERROR
        
    def __call__(self, *args):
      if os.name == 'posix':
        ct.set_errno(0)
      else:
        ct.set_last_error(0)
              
      try:
        return ct._CFuncPtr.__call__(self, *args)
      finally:
        if os.name == 'posix':
          errno = ct.get_errno()
        else:
          errno = ct.get_last_error()

        if errno == raise_error_errno_value:
          raise NameError('raise_error')
                  
  def __init__(self, name, raise_error=True):
    
    base_path = path
    
    if ( base_path is None ):
      base_path = os.getenv('PYTHON_DLLX_PATH', '')
      
    for prefix in ['lib', './lib', '', './', './cyg', 'cyg']:  
      for suffix in ['.dll', '.so']:
        
        full_path = os.path.join(base_path, prefix + name + suffix)
        
        if ( os.path.isfile(full_path) ):
          ct.CDLL.__init__(self, full_path, use_errno=True)
          
          if raise_error:
            self.raise_error_throw.restype = None
            self.raise_error_throw.argtypes = [ ct.c_bool, ct.c_int ]
            
            self.raise_error_throw(True, raise_error_errno_value)
            
            del self._FuncPtr
            
          return
    
    raise NameError('cannot find DSO ' + name)

