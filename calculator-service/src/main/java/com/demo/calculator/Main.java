package com.demo.calculator;

public class Main {

    public static void main(String[] args) {
        Calculator calculator = new Calculator();
        System.out.println("calculator-service: 6 * 7 = " + calculator.multiply(6, 7));
    }
}
