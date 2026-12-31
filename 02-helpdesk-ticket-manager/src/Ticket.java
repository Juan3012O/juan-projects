public class Ticket {
    private int id;
    private String customer;
    private String subject;
    private String priority;
    private String status;

    public Ticket(int id, String customer, String subject, String priority) {
        this.id = id;
        this.customer = customer;
        this.subject = subject;
        this.priority = priority;
        this.status = "Open";
    }

    public int getId() { return id; }
    public String getCustomer() { return customer; }
    public String getSubject() { return subject; }
    public String getPriority() { return priority; }
    public String getStatus() { return status; }

    public void setStatus(String status) { this.status = status; }

    public void display() {
        System.out.printf("#%-3d | %-18s | %-25s | %-8s | %s%n",
                id, customer, subject, priority, status);
    }
}
