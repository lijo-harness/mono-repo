package com.demo.greeting;

public class Main {

    public static void main(String[] args) {
        GreetingService service = new GreetingService();
        System.out.println("greeting-service: " + service.greet("Harness"));
    }
}
