class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:

        email_graph = defaultdict(list)
        email_to_name = {}

        for account in accounts:

            name = account[0]
            first_email = account[1]

            for email in account[1:]:

                email_to_name[email] = name

                if email != first_email:
                    email_graph[first_email].append(email)
                    email_graph[email].append(first_email)

        visited = set()
        result = []

        def dfs(email, merged_emails):

            visited.add(email)
            merged_emails.append(email)

            for neighbor in email_graph[email]:

                if neighbor not in visited:
                    dfs(neighbor, merged_emails)

        # Find connected components
        for email in email_to_name:

            if email not in visited:

                merged_emails = []

                dfs(email, merged_emails)

                merged_emails.sort()

                name = email_to_name[email]

                result.append(
                    [name] + merged_emails
                )

        return result