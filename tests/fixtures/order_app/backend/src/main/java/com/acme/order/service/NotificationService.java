package com.acme.order.service;

import com.acme.order.domain.Order;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.stereotype.Service;

@Service
public class NotificationService {
    private final JavaMailSender mailSender;

    public NotificationService(JavaMailSender mailSender) {
        this.mailSender = mailSender;
    }

    public void notifyApproved(Order order) {
        SimpleMailMessage message = new SimpleMailMessage();
        message.setSubject("Order " + order.getId() + " approved");
        mailSender.send(message);
    }
}
