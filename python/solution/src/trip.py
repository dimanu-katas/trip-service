from python.solution.src.exceptions import DependendClassCallDuringUnitTestException
from python.solution.src.user import User


class Trip:
  pass


class TripRepository:
  @staticmethod
  def find_trips_of(user: User) -> list[Trip]:
    raise DependendClassCallDuringUnitTestException("TripDAO should not be invoked on an unit test.")