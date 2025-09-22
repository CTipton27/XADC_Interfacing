# 2025-08-04T10:01:46.578236700
import vitis

client = vitis.create_client()
client.set_workspace(path="XADC_Interfacing")

platform = client.get_component(name="freeRTOS_Platform")
status = platform.build()

comp = client.get_component(name="XADC_LED_Blink")
comp.build()

comp = client.create_app_component(name="led_blinker",platform = "$COMPONENT_LOCATION/../freeRTOS_Platform/export/freeRTOS_Platform/freeRTOS_Platform.xpfm",domain = "freertos_ps7_cortexa9_0")

status = platform.build()

comp = client.get_component(name="led_blinker")
comp.build()

status = platform.build()

comp.build()

client.delete_component(name="XADC_LED_Blink")

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

vitis.dispose()

