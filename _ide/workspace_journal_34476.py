# 2025-08-03T10:01:55.509319100
import vitis

client = vitis.create_client()
client.set_workspace(path="XADC_Interfacing")

comp = client.create_app_component(name="freertos_hello_world",platform = "$COMPONENT_LOCATION/../freeRTOS_Platform/export/freeRTOS_Platform/freeRTOS_Platform.xpfm",domain = "freertos_ps7_cortexa9_0",template = "freertos_hello_world")

client.delete_component(name="freertos_hello_world")

platform = client.get_component(name="freeRTOS_Platform")
domain = platform.add_domain(cpu = "ps7_cortexa9_1",os = "standalone",name = "dbx",display_name = "dbx",support_app = "peripheral_tests")

comp = client.create_app_component(name="peripheral_tests",platform = "$COMPONENT_LOCATION/../freeRTOS_Platform/export/freeRTOS_Platform/freeRTOS_Platform.xpfm",domain = "dbx",template = "peripheral_tests")

client.delete_component(name="peripheral_tests")

status = platform.build()

comp = client.get_component(name="XADC_LED_Blink")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = comp.clean()

status = platform.build()

comp.build()

status = platform.build()

status = platform.build()

comp.build()

vitis.dispose()

