# 2025-08-21T16:33:29.924794
import vitis

client = vitis.create_client()
client.set_workspace(path="XADC_Interfacing")

platform = client.get_component(name="freeRTOS_Platform")
status = platform.build()

status = platform.build()

comp = client.get_component(name="external_LED")
comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp.build()

status = platform.build()

comp = client.get_component(name="led_blinker")
comp.build()

vitis.dispose()

