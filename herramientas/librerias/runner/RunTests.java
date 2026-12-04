import java.lang.reflect.Constructor;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.stream.Stream;

/** Minimal runner: finds compiled test classes in a directory and runs their @Test methods. */
public final class RunTests {

  public static void main(String[] args) throws Exception {
    Path classesDir = Path.of(args[0]);
    List<String> classNames;
    try (Stream<Path> files = Files.walk(classesDir)) {
      classNames =
          files
              .filter(p -> p.toString().endsWith("Test.class"))
              .map(p -> classesDir.relativize(p).toString())
              .map(s -> s.substring(0, s.length() - ".class".length()).replace('/', '.'))
              .sorted()
              .toList();
    }
    int passed = 0;
    int failed = 0;
    for (String name : classNames) {
      Class<?> type = Class.forName(name);
      for (Method method : type.getDeclaredMethods()) {
        if (!method.isAnnotationPresent(org.junit.jupiter.api.Test.class)) {
          continue;
        }
        Constructor<?> constructor = type.getDeclaredConstructor();
        constructor.setAccessible(true);
        Object instance = constructor.newInstance();
        method.setAccessible(true);
        try {
          method.invoke(instance);
          passed++;
        } catch (InvocationTargetException e) {
          failed++;
          System.out.println("FAIL " + type.getSimpleName() + "." + method.getName());
          Throwable cause = e.getCause();
          System.out.println("     " + cause);
          for (StackTraceElement el : cause.getStackTrace()) {
            if (el.getClassName().startsWith("io.github")) {
              System.out.println("       at " + el);
            }
          }
        }
      }
    }
    System.out.println("passed=" + passed + " failed=" + failed);
    System.exit(failed == 0 ? 0 : 1);
  }
}
