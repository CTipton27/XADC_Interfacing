# Additional clean files
cmake_minimum_required(VERSION 3.16)

if("${CONFIG}" STREQUAL "" OR "${CONFIG}" STREQUAL "")
  file(REMOVE_RECURSE
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\ps7_cortexa9_1\\dbx\\bsp\\include\\sleep.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\ps7_cortexa9_1\\dbx\\bsp\\include\\xiltimer.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\ps7_cortexa9_1\\dbx\\bsp\\include\\xtimer_config.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\ps7_cortexa9_1\\dbx\\bsp\\lib\\libxiltimer.a"
  )
endif()
