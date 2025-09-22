// adc_task.c
#include "FreeRTOS.h"
#include "task.h"
#include "xsysmon.h"
#include "xparameters.h"
#include "common.h"

static XSysMon SysMonInst;

void vAdcSamplerTask(void *pvParameters)
{
    int Status;
    u16 RawData;
    float Voltage;
    Status = XSysMon_CfgInitialize(&SysMonInst,
        XSysMon_LookupConfig(XPAR_XADC_WIZ_0_BASEADDR),
        XPAR_XADC_WIZ_0_BASEADDR);

    if (Status != XST_SUCCESS) {
        vTaskDelete(NULL);
    }

    while (1) {
        RawData = XSysMon_GetAdcData(&SysMonInst, XSM_CH_AUX_MIN + 6); // AD6 = VAUX6
        Voltage = ((float)RawData / 4096.0f) * 1.0f;

        // Send voltage to queue
        xQueueSend(xAdcQueue, &Voltage, portMAX_DELAY);

        vTaskDelay(pdMS_TO_TICKS(100)); // 10 Hz sampling
    }
}
