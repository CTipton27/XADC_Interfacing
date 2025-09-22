/* FreeRTOS includes. */
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "timers.h"

/* Xilinx includes. */
#include "xil_printf.h"
#include "xparameters.h"

/* Task includes. */
#include "common.h"
#include "adc_task.h"
#include "variable_led_task.h"

#define TIMER_ID	1
#define TIMER_CHECK_THRESHOLD	9

/* Custom definitions. */
QueueHandle_t xAdcQueue;
/*-----------------------------------------------------------*/

int main( void ) {
    xAdcQueue = xQueueCreate(10, sizeof(float));
        if (xAdcQueue == NULL) {
            xil_printf("Queue creation failed.\r\n");
            while(1);  // Don't continue without the queue
    }    
    BaseType_t status;

    status = xTaskCreate(vAdcSamplerTask, "ADC Task", 1000, NULL, tskIDLE_PRIORITY + 1, NULL);
    if (status != pdPASS) {
        xil_printf("ADC Task creation failed.\r\n");
        while(1);
    }

    status = xTaskCreate(vVariableLEDTask, "LED Task", 1000, NULL, tskIDLE_PRIORITY + 1, NULL);
    if (status != pdPASS) {
        xil_printf("LED Task creation failed.\r\n");
        while(1);
    }    

    vTaskStartScheduler();
    for( ;; );
}