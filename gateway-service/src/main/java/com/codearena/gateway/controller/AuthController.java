package com.codearena.gateway.controller;

import com.codearena.gateway.security.JwtService;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import reactor.core.publisher.Mono;

import java.util.UUID;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final JwtService jwtService;

    public AuthController(JwtService jwtService) {
        this.jwtService = jwtService;
    }

    @PostMapping("/guest")
    public Mono<GuestTokenResponse> issueGuestToken() {
        return Mono.fromSupplier(() -> {
            String guestId = "guest-" + UUID.randomUUID();
            String token =
                    jwtService.generateGuestToken(guestId);
            return new GuestTokenResponse(guestId, "GUEST",
                    token);
        });
    }

    public record GuestTokenResponse(
            String userId,
            String role,
            String token) {
    }
}
