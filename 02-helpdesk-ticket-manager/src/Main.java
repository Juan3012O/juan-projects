import java.util.ArrayList;
import java.util.Scanner;

public class Main {
    private static ArrayList<Ticket> tickets = new ArrayList<>();
    private static Scanner scanner = new Scanner(System.in);
    private static int nextId = 1;

    public static void main(String[] args) {
        boolean running = true;
        while (running) {
            System.out.println("\nHELPDESK TICKET MANAGER");
            System.out.println("1. Create ticket");
            System.out.println("2. View all tickets");
            System.out.println("3. Search ticket");
            System.out.println("4. Update ticket status");
            System.out.println("5. Exit");
            System.out.print("Choose an option: ");
            String option = scanner.nextLine();
            switch (option) {
                case "1": createTicket(); break;
                case "2": showTickets(); break;
                case "3": searchTicket(); break;
                case "4": updateStatus(); break;
                case "5": running = false; System.out.println("Goodbye."); break;
                default: System.out.println("Please choose an option from 1 to 5.");
            }
        }
    }

    private static void createTicket() {
        System.out.print("Customer name: ");
        String customer = scanner.nextLine().trim();
        System.out.print("Issue subject: ");
        String subject = scanner.nextLine().trim();
        if (customer.isEmpty() || subject.isEmpty()) {
            System.out.println("Customer and subject are required.");
            return;
        }
        System.out.print("Priority (Low/Medium/High): ");
        String priority = scanner.nextLine().trim();
        if (!priority.equalsIgnoreCase("Low")
                && !priority.equalsIgnoreCase("Medium")
                && !priority.equalsIgnoreCase("High")) {
            System.out.println("Invalid priority.");
            return;
        }
        Ticket ticket = new Ticket(nextId, customer, subject, priority);
        tickets.add(ticket);
        System.out.println("Ticket created with ID " + nextId + ".");
        nextId++;
    }

    private static void showTickets() {
        if (tickets.isEmpty()) {
            System.out.println("There are no tickets.");
            return;
        }
        printHeader();
        for (Ticket ticket : tickets) ticket.display();
    }

    private static void searchTicket() {
        System.out.print("Enter ticket ID: ");
        int id = readId();
        if (id == -1) return;
        Ticket ticket = findTicket(id);
        if (ticket == null) System.out.println("Ticket not found.");
        else { printHeader(); ticket.display(); }
    }

    private static void updateStatus() {
        System.out.print("Enter ticket ID: ");
        int id = readId();
        if (id == -1) return;
        Ticket ticket = findTicket(id);
        if (ticket == null) {
            System.out.println("Ticket not found.");
            return;
        }
        System.out.print("New status (Open/In Progress/Closed): ");
        String status = scanner.nextLine().trim();
        if (!status.equalsIgnoreCase("Open")
                && !status.equalsIgnoreCase("In Progress")
                && !status.equalsIgnoreCase("Closed")) {
            System.out.println("Invalid status.");
            return;
        }
        ticket.setStatus(status);
        System.out.println("Ticket status updated.");
    }

    private static Ticket findTicket(int id) {
        for (Ticket ticket : tickets) {
            if (ticket.getId() == id) return ticket;
        }
        return null;
    }

    private static int readId() {
        try { return Integer.parseInt(scanner.nextLine()); }
        catch (NumberFormatException error) {
            System.out.println("Enter a valid ticket ID.");
            return -1;
        }
    }

    private static void printHeader() {
        System.out.println("\nID   | CUSTOMER           | SUBJECT                   | PRIORITY | STATUS");
        System.out.println("--------------------------------------------------------------------------");
    }
}
