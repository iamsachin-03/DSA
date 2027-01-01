from collections import defaultdict
class Solution:
    def accountsMerge(self, accounts):
        # --------------------------------------------------
        # STEP 1: Initialize graph and email-to-name mapping.
        # --------------------------------------------------
        # Key   = email address.
        # Value = list of directly connected email addresses.
        graph = defaultdict(list)

        # Maps every email address to its account owner's name.
        email_to_name = {}
        # --------------------------------------------------
        # STEP 2: Build the email graph.
        # --------------------------------------------------

        for account in accounts:
            # First element represents the person's name.
            name = account[0]
            # Remaining elements are email addresses.
            emails = account[1:]
            # Use the first email as the anchor node.
            first_email = emails[0]
            # Process every email belonging to this account.
            for email in emails:
                # Store the owner name for this email.
                email_to_name[email] = name
                # Connect the anchor email to the current email.
                # These are undirected graph connections.
                graph[first_email].append(email)
                graph[email].append(first_email)
        # print("formed graph is", graph)
        # --------------------------------------------------
        # STEP 3: Initialize DFS traversal structures.
        # --------------------------------------------------
        # Tracks emails already visited during DFS.
        visited = set()
        # Stores the final merged accounts.
        result = []

        def dfs(email, merged_emails):
            # Mark the current email as visited.
            visited.add(email)
            # Add this email to the current component.
            merged_emails.append(email)
            # Explore all emails connected to the current email.
            for neighbor in graph[email]:
                # Avoid visiting an email multiple times.
                if neighbor not in visited:
                    # Recursively explore the neighbor.
                    dfs(neighbor, merged_emails)

        # --------------------------------------------------
        # STEP 4: Find all connected components.
        # --------------------------------------------------
        # Iterate through every unique email in the graph.
        for email in graph:
            # Skip emails already included in a component.
            if email in visited:
                continue
            # Stores all emails belonging to this person.
            merged_emails = []
            # DFS discovers the entire connected component.
            dfs(email, merged_emails)
            # --------------------------------------------------
            # STEP 5: Sort emails and construct the account.
            # --------------------------------------------------
            # Emails must be returned alphabetically.
            merged_emails.sort()
            # Every email in this component belongs to the same person, so we can use its mapped name.
            name = email_to_name[email]
            # Construct the merged account.
            result.append([name] + merged_emails)
        return result

