package com.codearena.events;

import jakarta.validation.constraints.NotBlank;

public record SubmissionEvent(
        @NotBlank String submissionId,
        @NotBlank String roomCode,
        @NotBlank String userId,
        @NotBlank String problemId,
        @NotBlank String language,
        @NotBlank String sourceCode,
        long submittedAtEpochMs
) {
}
