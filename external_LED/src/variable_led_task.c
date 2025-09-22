// variable_led_task.c
#include "FreeRTOS.h"
#include "task.h"
#include "xgpio.h"
#include "xparameters.h"
#include "common.h"

static XGpio XGpioInst;

void vVariableLEDTask(void *pvParameters)
{
    int Status;
    float Voltage;
    Status = XGpio_CfgInitialize(&XGpioInst,
        XGpio_LookupConfig(XPAR_AXI_GPIO_0_BASEADDR),
        XPAR_AXI_GPIO_0_BASEADDR);

    if (Status != XST_SUCCESS) {
        vTaskDelete(NULL);
    }
    
    XGpio_SetDataDirection(&XGpioInst, 1, 0x0);

    while (1) {
        if (xQueueReceive(xAdcQueue, &Voltage, portMAX_DELAY) == pdPASS) { //Item in queue, adjust LED
            int led_pattern = (int)(Voltage * 15.0f);
            
            XGpio_DiscreteWrite(&XGpioInst, 1, led_pattern);
        }
    }
}