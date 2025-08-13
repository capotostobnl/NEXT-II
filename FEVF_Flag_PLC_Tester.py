"""This module is the main module for testing ALSu
External Interface Board Modules.

M. Capotosto
3/21/2025
NSLS-II Diagnostics and Instrumentation"""

import csv
import sys
import os
from datetime import datetime
from time import sleep
from pylogix import PLC

# *************************************************************************
# ******Set Insturment IP Addresses******

#Cell 9: 10.0.128.130

PLC_IP_ADDRESS = "10.0.128.130"  # Set PLC IP Address here
# *************************************************************************
# ******Create Instrument Objects******
plc = PLC()
plc.IPAddress = PLC_IP_ADDRESS
# *************************************************************************

def plc_init():
    """Initialize PLC to all outputs OFF"""
    print("Initializing PLC....Make sure flag is extracted, set flag reset bit, then read FLAG_ERR bit")
    print(plc.Write("FLAG_RST", 1))
    print(f'Extract the flag...{plc.Write("FLAG_SET.0", 0)}')
    print(f'Flag Error Bit: {plc.Read("FLAG_ERR")}')
    sleep(0.5)
# **********************************************************************************

def main():
    print(f'Flag IN Limit Switch bit: {plc.Read("Flag_IN")}')
    print(f'Flag OUT Limit Switch Bit: {plc.Read("Flag_OUT")}')
    print('Make sure the flag is showing retracted... <return>')  
    sleep(2)
    print(f'INSERT The flag: {plc.Write("FLAG_SET.0", 1)}')
    sleep(2)
    print(f'Flag IN bit: {plc.Read("Flag_IN")}')
    print(f'Flag OUT bit: {plc.Read("Flag_OUT")}')
    input('Check that the flag is showing INSERTED... <return>')
    sleep(5)
    print(f'Setting Flag LED: {plc.Write("FLAG_LED", int(32767))}')
    input('Check the LED turned on!... <return>')
    sleep(5)
    print(f'RTD 1: {plc.Read("SR_BI_C09_XBPM_RTD1")}')
    sleep(2)
    print(f'RTD 2: {plc.Read("SR_BI_C09_XBPM_RTD2")}')
    sleep(2)
    input('Check both RTDs show a valid temperature... <return>')
    print(f'Retracting the flag!: {plc.Write("FLAG_SET.0", 0)}')
    sleep(2)
    print(f'Flag IN bit: {plc.Read("Flag_IN")}')
    print(f'Flag OUT bit: {plc.Read("Flag_OUT")}')
    input('Ensure the flag shows retracted state! <return>')
    print(f'Disable LED illuminator: {plc.Write("FLAG_LED", int(0))}')
    sleep(2)
    input('Make sure the LED shut off! <return>')
    print("Exiting...")
    sleep(0.5)
    sys.exit(0)

plc_init()
main()
