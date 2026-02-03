Most business datasets (like those for Manufacturing or Banking) are split into multiple files to save space and reduce redundancy. This is known as Normalization.

Manufacturing: One CSV for Machines, one for Maintenance_Logs, and one for Factory_Locations.

Banking: One CSV for Accounts, one for Transactions, and one for Customers.

Once you run the script above, these separate files become "linked" inside your .db file, allowing you to run complex JOIN queries
