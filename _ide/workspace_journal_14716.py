# 2025-08-12T10:57:48.910197
import vitis

client = vitis.create_client()
client.set_workspace(path="XADC_Interfacing")

comp = client.clone_component(name="led_blinker",new_name="external_LED")

platform = client.get_component(name="freeRTOS_Platform")
status = platform.build()

comp = client.get_component(name="external_LED")
comp.build()

vitis.dispose()

