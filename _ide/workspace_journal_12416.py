# 2025-08-02T11:36:24.647876700
import vitis

client = vitis.create_client()
client.set_workspace(path="XADC_Interfacing")

platform = client.create_platform_component(name = "freeRTOS_Platform",hw_design = "$COMPONENT_LOCATION/../xadc_led_block_wrapper.xsa",os = "freertos",cpu = "ps7_cortexa9_0",domain_name = "freertos_ps7_cortexa9_0")

comp = client.create_app_component(name="XADC_LED_Blinik",platform = "$COMPONENT_LOCATION/../freeRTOS_Platform/export/freeRTOS_Platform/freeRTOS_Platform.xpfm",domain = "freertos_ps7_cortexa9_0")

client.delete_component(name="XADC_LED_Blinik")

comp = client.create_app_component(name="XADC_LED_Blink",platform = "$COMPONENT_LOCATION/../freeRTOS_Platform/export/freeRTOS_Platform/freeRTOS_Platform.xpfm",domain = "freertos_ps7_cortexa9_0",template = "freertos_hello_world")

platform = client.get_component(name="freeRTOS_Platform")
status = platform.build()

status = platform.build()

comp = client.get_component(name="XADC_LED_Blink")
comp.build()

status = platform.build()

status = platform.build()

status = platform.build()

status = platform.build()

comp.build()

vitis.dispose()

