# Helpdesk Ticket Manager

A small Java console program for keeping track of customer support tickets. You can create tickets, look them up and change their status.

## What it does

- Create a ticket with a customer name, subject and priority.
- List all tickets.
- Search for a ticket by its ID.
- Change a ticket's status.
- Check input before saving a ticket.

## Run it

You need Java JDK 11 or newer. From this folder, compile and run the program with:

```bash
javac src/Ticket.java src/Main.java
java -cp src Main
```

Tickets are kept in memory, so they are cleared when the program is closed.

## Built with

Java, classes, objects, ArrayList and basic object-oriented programming.
