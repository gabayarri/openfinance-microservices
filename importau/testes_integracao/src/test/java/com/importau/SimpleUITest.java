package com.importau;

import io.github.bonigarcia.wdm.WebDriverManager;
import org.apache.commons.io.FileUtils;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.OutputType;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;

import java.io.File;
import java.io.IOException;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class SimpleUITest {
    
    private WebDriver driver;
    private String screenshotDir;
    
    @BeforeEach
    public void setUp() {
        WebDriverManager.chromedriver().setup();
        
        ChromeOptions options = new ChromeOptions();
        options.addArguments("--headless");
        options.addArguments("--no-sandbox");
        options.addArguments("--disable-dev-shm-usage");
        options.addArguments("--disable-gpu");
        options.addArguments("--window-size=1920,1080");
        
        driver = new ChromeDriver(options);
        
        // Create screenshot directory with timestamp
        String timestamp = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyy_MM_dd_HH_mm"));
        screenshotDir = "screenshots/" + timestamp;
        new File(screenshotDir).mkdirs();
        
        System.out.println("Screenshots will be saved to: " + screenshotDir);
    }
    
    @AfterEach
    public void tearDown() {
        if (driver != null) {
            driver.quit();
        }
    }
    
    @Test
    public void testSwaggerUI() throws IOException, InterruptedException {
        String baseUrl = "http://localhost:8001";
        
        // Test 1: Access Swagger UI
        driver.get(baseUrl + "/docs");
        Thread.sleep(2000); // Wait for page to load
        captureScreenshot("swagger_ui_inicial");
        
        // Test 2: Access health endpoint
        driver.get(baseUrl + "/health");
        Thread.sleep(1000);
        captureScreenshot("health_endpoint");
        
        // Test 3: Back to docs and capture full page
        driver.get(baseUrl + "/docs");
        Thread.sleep(2000);
        captureScreenshot("documentacao_completa");
        
        System.out.println("✅ UI tests completed successfully!");
        System.out.println("📸 Screenshots saved in: " + screenshotDir);
    }
    
    private void captureScreenshot(String fileName) throws IOException {
        TakesScreenshot takesScreenshot = (TakesScreenshot) driver;
        File sourceFile = takesScreenshot.getScreenshotAs(OutputType.FILE);
        File destFile = new File(screenshotDir + "/" + fileName + ".png");
        FileUtils.copyFile(sourceFile, destFile);
        System.out.println("Screenshot captured: " + destFile.getAbsolutePath());
    }
}
