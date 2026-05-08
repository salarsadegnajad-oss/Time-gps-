from jnius import autoclass

class AndroidAPI:

    def __init__(self):
        activity = autoclass("org.kivy.android.PythonActivity").mActivity
        Context = autoclass("android.content.Context")

        self.battery = activity.getSystemService(Context.BATTERY_SERVICE)
        self.telephony = activity.getSystemService(Context.TELEPHONY_SERVICE)

        self.BatteryManager = autoclass("android.os.BatteryManager")

    def get_battery(self):
        try:
            return self.battery.getIntProperty(self.BatteryManager.BATTERY_PROPERTY_CAPACITY)
        except:
            return 0

    def get_signal(self):
        try:
            info = self.telephony.getAllCellInfo()
            if info and len(info) > 0:
                return info.get(0).getCellSignalStrength().getDbm()
        except:
            return 0
