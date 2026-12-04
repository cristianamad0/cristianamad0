package org.junit.jupiter.api;

import java.util.Objects;

/** Local stand-in for the subset of JUnit's Assertions that the libraries' tests use. */
public final class Assertions {

  private Assertions() {}

  public static void assertEquals(Object expected, Object actual) {
    if (!Objects.equals(expected, actual)) {
      throw new AssertionError("expected: <" + expected + "> but was: <" + actual + ">");
    }
  }

  public static void assertEquals(long expected, long actual) {
    if (expected != actual) {
      throw new AssertionError("expected: <" + expected + "> but was: <" + actual + ">");
    }
  }

  public static void assertEquals(int expected, int actual) {
    assertEquals((long) expected, (long) actual);
  }

  public static void assertNotEquals(Object unexpected, Object actual) {
    if (Objects.equals(unexpected, actual)) {
      throw new AssertionError("expected not equal to: <" + unexpected + ">");
    }
  }

  public static void assertTrue(boolean condition) {
    if (!condition) {
      throw new AssertionError("expected: <true> but was: <false>");
    }
  }

  public static void assertTrue(boolean condition, String message) {
    if (!condition) {
      throw new AssertionError(message);
    }
  }

  public static void assertFalse(boolean condition) {
    if (condition) {
      throw new AssertionError("expected: <false> but was: <true>");
    }
  }

  public static void assertNotNull(Object value) {
    if (value == null) {
      throw new AssertionError("expected: not <null>");
    }
  }

  public interface Executable {
    void execute() throws Throwable;
  }

  public static <T extends Throwable> T assertThrows(Class<T> type, Executable executable) {
    try {
      executable.execute();
    } catch (Throwable thrown) {
      if (type.isInstance(thrown)) {
        return type.cast(thrown);
      }
      throw new AssertionError("expected " + type.getName() + " but got " + thrown, thrown);
    }
    throw new AssertionError("expected " + type.getName() + " to be thrown, but nothing was");
  }

  public static void assertDoesNotThrow(Executable executable) {
    try {
      executable.execute();
    } catch (Throwable thrown) {
      throw new AssertionError("unexpected exception: " + thrown, thrown);
    }
  }
}
