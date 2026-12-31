import { Component, onWillStart, signal, useProps } from "@odoo/owl";
import { rpc } from "@web/core/network/rpc";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardActionServiceProps } from "@web/webclient/actions/action_plugin";

export class StudentCounter extends Component {
    static template = "student_management.StudentCounter";
    props = useProps({ ...standardActionServiceProps });

    setup() {
        this.notification = useService("notification");
        this.count = signal(0);
        onWillStart(() => this.load());
    }

    async load() {
        this.count.set(await rpc("/student_management/count", { state: "enrolled" }));
    }

    async onClickRefresh() {
        await this.load();
        this.notification.add("Count refreshed", { type: "success" });
    }
}

registry.category("actions").add("student_management.counter", StudentCounter);
