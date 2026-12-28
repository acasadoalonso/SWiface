from datetime import date, timedelta, timezone, tzinfo
from zoneinfo import ZoneInfo

from astral import Observer
from astral.sun import sunrise, sunset


def getSunriseSunset(latitude, longitude, tz, day=None):
    """Return {'sunrise': datetime, 'sunset': datetime} in local time.

    A value is None if that event doesn't happen on that day.
    """
    if isinstance(tz, str):
        tz = ZoneInfo(tz)
    elif not isinstance(tz, tzinfo):
        tz = timezone(timedelta(hours=float(tz)))

    day = day or date.today()
    observer = Observer(latitude=float(latitude), longitude=float(longitude))

    result = {}
    for name, func in (("sunrise", sunrise), ("sunset", sunset)):
        try:
            result[name] = func(observer, date=day, tzinfo=tz)
        except ValueError:
            result[name] = None
    return result

sunriseset = getSunriseSunset(44.0, -3.0, "Europe/Madrid")
sunrise = sunriseset['sunrise']
sunset = sunriseset['sunset']
print("Sunrise:", sunrise, "Sunset:", sunset)
