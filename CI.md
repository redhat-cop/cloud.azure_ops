# CI

## cloud.azure_ops Collection

GitHub Actions are used to run the Continuous Integration for the redhat-cop/cloud.azure_ops collection. The workflows can be found in [`.github/workflows`](.github/workflows).

Most checks are callers for the reusable workflows maintained in [eco-ansible-content/collections-standards](https://github.com/eco-ansible-content/collections-standards). The shared workflow pins are kept current by Dependabot.

| Workflow | Description |
| ------ |-------|
| Certification | Automation Hub certification checks and ansible-test sanity across the supported ansible-core versions |
| Units | `ansible-test units` across the ansible-core/Python matrix defined in collections-standards; uploads the coverage artifact consumed by SonarCloud |
| Integration | `ansible-test integration` against real Azure resources (see below) |
| Changelog | Checks for the presence of changelog fragments in pull requests |
| Docs lint | `antsibull-docs lint-collection-docs` with plugin docs and link checks |
| SonarCloud | SonarCloud analysis of the Units coverage report |
| Linters | ansible-lint and tox linters |
| Sanity | ansible-test sanity |
| Galaxy importer | galaxy-importer checks on the built collection |

## Integration tests

The integration targets under `tests/integration/targets/` are marked `cloud/azure` and create real Azure resources. They only run when a `tests/integration/cloud-config-azure.ini` config file is present; the [Integration workflow](.github/workflows/integration.yml) generates it from repository secrets.

The following repository secrets must be configured:

| Secret | Description |
| ------ | ----------- |
| AZURE_CLIENT_ID | Service principal client id (appId) |
| AZURE_SECRET | Service principal client secret |
| AZURE_TENANT | Tenant id |
| AZURE_SUBSCRIPTION_ID | Subscription id to run the tests against |

The service principal needs permission to create and delete resource groups and the resources the test targets create in the subscription. The workflow creates and deletes the shared resource groups (`resource_group` / `resource_group_secondary`) used by the tests.

To run the integration tests locally, create `tests/integration/cloud-config-azure.ini` (see the [template in the ansible-core repository](https://github.com/ansible/ansible/blob/devel/test/lib/ansible_test/config/cloud-config-azure.ini.template)) and run:

```console
ansible-test integration --docker default -v
```
