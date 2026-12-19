package com.codearena.gateway.security;

import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import javax.crypto.SecretKey;
import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.Date;

@Service
public class JwtService {

    private static final String DEFAULT_SECRET =
            "codearena-dev-super-secret-signing-key-256bit-minimum";

    private final SecretKey signingKey;
    private final long guestTtlSeconds;
    private final long userTtlSeconds;

    public JwtService(
            @Value("${codearena.jwt.secret:" + DEFAULT_SECRET
                    + "}")
            String secret,
            @Value("${codearena.jwt.guest-ttl-seconds:7200}")
            long guestTtlSeconds,
            @Value("${codearena.jwt.user-ttl-seconds:86400}")
            long userTtlSeconds) {
        byte[] keyBytes =
                secret.getBytes(StandardCharsets.UTF_8);
        this.signingKey = Keys.hmacShaKeyFor(keyBytes);
        this.guestTtlSeconds = guestTtlSeconds;
        this.userTtlSeconds = userTtlSeconds;
    }

    public String generateGuestToken(String guestId) {
        return generateToken(guestId, "GUEST",
                guestTtlSeconds);
    }

    public String generateUserToken(String userId) {
        return generateToken(userId, "USER", userTtlSeconds);
    }

    private String generateToken(String subject, String role,
                                 long ttl) {
        Instant now = Instant.now();
        return Jwts.builder()
                .subject(subject)
                .claim("role", role)
                .issuedAt(Date.from(now))
                .expiration(Date.from(now.plusSeconds(ttl)))
                .signWith(signingKey, Jwts.SIG.HS256)
                .compact();
    }

    public Claims validateAndParse(String token) {
        return Jwts.parser()
                .verifyWith(signingKey)
                .build()
                .parseSignedClaims(token)
                .getPayload();
    }
}
