class UndergroundSystem:
    def __init__(self):
        # MAP 1: Active check-in information.
        # Key   = customer ID
        # Value = (starting station, check-in time)
        #
        # Example:
        # {
        #     45: ("Leyton", 3),
        #     32: ("Paradise", 8)
        # }
        #
        # This allows us to find a customer's starting information in O(1) average time using their ID.
        self.checkInData = {}

        # MAP 2: Aggregated journey statistics.
        #
        # Key   = (starting station, ending station)
        # Value = [total travel time, number of completed trips]
        #
        # Example:
        # {
        #     ("Leyton", "Waterloo"): [36, 3],
        #     ("Paradise", "Cambridge"): [14, 1]
        # }
        #
        # We store only the sum and count instead of every journey.
        # This makes average-time queries O(1) instead of O(K).
        self.journeyData = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:

        # Record the customer's starting station and check-in time.
        # We use ID as the key because each customer can have only one active check-in at a time.
        # If the customer later checks out, we can retrieve this information directly using their ID.
        self.checkInData[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:

        # Step 1: Retrieve the customer's check-in details.
        # startStation = station where the customer entered
        # startTime    = time when the customer entered

        startStation, startTime = self.checkInData[id]

        # Step 2: Calculate the actual journey duration.
        # Example:
        # Check-in time  = 3
        # Check-out time = 15
        # Travel duration = 15 - 3 = 12

        travelTime = t - startTime

        # Step 3: Identify the route.
        # Both stations are needed because travel direction matters.
        #
        # ("Leyton", "Waterloo") and
        # ("Waterloo", "Leyton")
        # must maintain separate statistics.
        route = (startStation, stationName)

        # Step 4: Check whether we have seen this route before.
        #
        # If this is the first completed journey on this route,
        # initialize its statistics:
        # [total travel time = 0, trip count = 0]
        if route not in self.journeyData:
            self.journeyData[route] = [0, 0]

        # Step 5: Update the route's cumulative travel time.
        #
        # Index 0 stores the sum of all travel durations.
        self.journeyData[route][0] += travelTime

        # Step 6: Increment the number of completed trips.
        #
        # Index 1 stores the total number of completed journeys.
        self.journeyData[route][1] += 1

        # Step 7: Remove the customer's active check-in record.
        #
        # The journey is complete, so we no longer need to keep
        # this customer in the active check-in map.
        del self.checkInData[id]

    def getAverageTime(self, startStation: str, endStation: str) -> float:

        # Step 1: Construct the route key.
        # This must match the exact direction of travel.
        route = (startStation, endStation)

        # Step 2: Retrieve the aggregated statistics.
        # totalTime    = sum of all travel durations
        # numberOfTrips = number of completed journeys
        totalTime, numberOfTrips = self.journeyData[route]

        # Step 3: Calculate and return the average.
        # No iteration is required because we have already
        # maintained the sum and count during checkOut().
        return totalTime / numberOfTrips
        


# Your UndergroundSystem object will be instantiated and called as such:
# obj = UndergroundSystem()
# obj.checkIn(id,stationName,t)
# obj.checkOut(id,stationName,t)
# param_3 = obj.getAverageTime(startStation,endStation)