FROM eclipse-temurin:17-jre
WORKDIR /app
# The jar is produced by the build step (mvn package) before the image step runs
COPY target/calculator-service-*.jar /app/app.jar
ENTRYPOINT ["java", "-cp", "/app/app.jar", "com.demo.calculator.Main"]
