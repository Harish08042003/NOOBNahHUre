import { describe, expect, it } from "vitest";

describe("evidence labels", () => {
  it("does not present missing values as zero", () => {
    const formatMetric = (value: number | null) => value === null ? "N/A" : value.toString();
    expect(formatMetric(null)).toBe("N/A");
    expect(formatMetric(0)).toBe("0");
  });
});
