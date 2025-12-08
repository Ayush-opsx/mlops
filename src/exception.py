from typing import Any
import sys
def error_messeges(error,error_detail:sys):
  _,_,exe_tb=error_detail.exc_info()
  file=exe_tb.tb_frame.f_code.co_filename
  error_message="Error occured in python script name [{0}] line number [{1}] error message[{2}]".format(
  file,exe_tb.tb_lineno,str(error))
  return error_message
class CustomException(Exception):
  def __init__ (self,error_message,error_detail:sys):
    super().__init__(error_message)
    self.error_message=error_messeges(error_message,error_detail=error_detail)
  def __str__(self):
    return self.error_message
