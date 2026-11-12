var builder = DistributedApplication.CreateBuilder(args);

var apiService = builder.AddProject<Projects.Chapter_6_ApiService>("apiservice")
    .WithHttpHealthCheck("/health");

builder.AddProject<Projects.Chapter_6_Web>("webfrontend")
    .WithExternalHttpEndpoints()
    .WithHttpHealthCheck("/health")
    .WithReference(apiService)
    .WaitFor(apiService);

builder.Build().Run();
