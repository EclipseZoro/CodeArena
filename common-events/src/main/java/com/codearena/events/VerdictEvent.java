package com.codearena.events;

import jakarta.validation.constraints.NotBlank;

public record VerdictEvent(
        @NotBlank String submissionId,
        @NotBlank String roomCode,
        @NotBlank String userId,
        @NotBlank String status,
        int passedTests,
        int totalTests,
        long executionTimeMs,
        long memoryUsedKb,
        String errorMessage,
        long judgedAtEpochMs
) {
}
