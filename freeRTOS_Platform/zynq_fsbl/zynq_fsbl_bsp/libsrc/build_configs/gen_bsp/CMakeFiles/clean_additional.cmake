# Additional clean files
cmake_minimum_required(VERSION 3.16)

if("${CONFIG}" STREQUAL "" OR "${CONFIG}" STREQUAL "")
  file(REMOVE_RECURSE
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\diskio.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\ff.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\ffconf.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\sleep.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\xilffs.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\xilffs_config.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\xilrsa.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\xiltimer.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\include\\xtimer_config.h"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\lib\\libxilffs.a"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\lib\\libxilrsa.a"
  "D:\\Projects\\XADC_Interfacing\\freeRTOS_Platform\\zynq_fsbl\\zynq_fsbl_bsp\\lib\\libxiltimer.a"
  )
endif()
