package com.codearena.events;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

import java.util.List;

public record MatchFinishedEvent(
        @NotBlank String matchId,
        @NotBlank String roomCode,
        @NotBlank String mode,
        @NotNull List<PlayerResult> rankings,
        long finishedAtEpochMs
) {
    public MatchFinishedEvent {
        rankings = rankings == null ? List.of() : List.copyOf(rankings);
    }

    public record PlayerResult(
            @NotBlank String userId,
            int rank,
            int score,
            long totalTimeMs
    ) {
    }
}
