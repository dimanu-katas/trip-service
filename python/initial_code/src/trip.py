from python.initial_code.src.exceptions import DependendClassCallDuringUnitTestException
from python.initial_code.src.user import User


class Trip:
  pass


class TripRepository:
  @staticmethod
  def find_trips_by_user(user: User) -> Trip:
    raise DependendClassCallDuringUnitTestException("TripDAO should not be invoked on an unit test.")