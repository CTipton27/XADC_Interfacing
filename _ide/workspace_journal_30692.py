# 2025-08-03T11:18:46.693974
import vitis

client = vitis.create_client()
client.set_workspace(path="XADC_Interfacing")

platform = client.get_component(name="freeRTOS_Platform")
status = platform.build()

comp = client.get_component(name="XADC_LED_Blink")
status = comp.clean()

status = platform.build()

comp.build()

vitis.dispose()

