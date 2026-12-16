import heapq

class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:

        # Process meetings in increasing original start-time order.
        #
        # This is essential: when meetings are delayed, the meeting
        # with the earlier original start time must get priority.
        meetings.sort()

        # -----------------------------------------------------
        # MIN-HEAP 1: Available rooms.
        # -----------------------------------------------------
        #
        # Initially, every room is available.
        #
        # We store only room numbers.
        # A min-heap ensures that we always get the smallest
        # available room number first.
        availableRooms = list(range(n))
        heapq.heapify(availableRooms)

        # -----------------------------------------------------
        # MIN-HEAP 2: Occupied rooms.
        # -----------------------------------------------------
        #
        # Each entry is:
        # (meeting ending time, room number)
        #
        # The heap sorts entries by:
        # 1. Earliest ending time.
        # 2. Smallest room number if ending times are equal.
        #
        # Initially, no rooms are occupied.
        occupiedRooms = []

        # meetingCount[i] stores how many meetings room i has hosted.
        meetingCount = [0] * n

        # Process meetings in their original start-time order.
        for start, end in meetings:

            # Duration must remain unchanged even if this meeting
            # has to wait for a room.
            duration = end - start

            # =================================================
            # STEP 1: Release all rooms that are free by 'start'.
            # =================================================
            #
            # A meeting ending exactly at 'start' does not overlap
            # with the new meeting because intervals are [start, end).
            #
            # Therefore, endTime <= start means the room is available.
            while occupiedRooms and occupiedRooms[0][0] <= start:

                # Remove the room with the earliest ending time.
                # The second tuple element gives its room number.
                endTime, room = heapq.heappop(occupiedRooms)

                # This room is now available.
                # Add its number to the available-room min-heap.
                heapq.heappush(availableRooms, room)

            # =================================================
            # STEP 2: Assign the current meeting to a room.
            # =================================================

            if availableRooms:

                # CASE 1: At least one room is available.
                #
                # Choose the smallest-numbered available room.
                room = heapq.heappop(availableRooms)

                # No delay is required.
                # The meeting starts at its original start time.
                newEndTime = end

            else:

                # CASE 2: Every room is occupied.
                #
                # Choose the room that becomes free earliest.
                #
                # Because occupiedRooms stores (endTime, room),
                # heap ordering also resolves ties by smaller room number.
                earliestEndTime, room = heapq.heappop(occupiedRooms)

                # Delay the meeting until this room becomes available.
                #
                # IMPORTANT:
                # Preserve the original meeting duration.
                #
                # Example:
                # Original meeting = [2, 7), duration = 5
                # Earliest room availability = 10
                # New meeting interval = [10, 15)
                newEndTime = earliestEndTime + duration

            # =================================================
            # STEP 3: Update the selected room's statistics.
            # =================================================

            # This room has hosted one more meeting.
            meetingCount[room] += 1

            # The room is now occupied until newEndTime.
            #
            # Push its updated ending time and room number
            # into the occupied-room min-heap.
            heapq.heappush(occupiedRooms, (newEndTime, room))

        # =====================================================
        # STEP 4: Find the room that hosted the most meetings.
        # =====================================================

        # Start with room 0 as the current answer.
        answer = 0

        # Visit rooms in increasing numerical order.
        for room in range(1, n):

            # Update only when we find a strictly larger count.
            #
            # If two rooms have the same count, we do not update.
            # Therefore, the smaller room number wins automatically.
            if meetingCount[room] > meetingCount[answer]:
                answer = room

        return answer